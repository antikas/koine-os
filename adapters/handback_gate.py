"""Optional end-of-turn check for replies that hand authorised work back.

Reads one Stop hook event from stdin and writes one JSON object to stdout:
{} to allow the stop, or a block decision with a fixed instruction. The last
reply is the only evidence. The check is a wording heuristic: it cannot see
live work, establish authority or grant approval.
"""

from __future__ import annotations

import json
import re
import sys

MAX_INPUT_BYTES = 256 * 1024
# Bounds regex backtracking on text without sentence breaks.
MAX_SENTENCE_CHARS = 800

REASON = (
    "The last reply hands back or leaves work that may still be yours to do. "
    "Continue the work already authorised, including its checks and private delivery steps. "
    "If a decision belongs to the owner, ask once, record the dependency, pause only the "
    "affected step and continue independent work. A pending request grants no permission, and "
    "this message is not an approval. Respect any user cancellation. If every remaining step "
    "is genuinely blocked, state the exact dependency and what has already been done."
)


def rx(pattern: str) -> re.Pattern[str]:
    return re.compile(pattern)


# Vocabulary. Messages are lowercased and code or quotations become cmd* tokens.
WORK = (
    r"(?:tests?|testing|suite|test suite|validations?|validator|checks?|verification|lint(?:er|ing)?|"
    r"builds?(?! (?:server|agent|cache|script))|pipeline|ci|benchmarks?|migrations?|branch|commits?|"
    r"changes?|patch|pull request|merge|push|work|tasks?|items?|steps?|implementation|"
    r"docs?|documentation|readme|changelog|refactor(?:ing)?|fix(?:es)?|cleanup|scripts?|"
    r"dependencies|packages?|files?|logs?|update|export|cmdroutine)"
)
CHECKS = (
    r"(?:tests?|suite|validations?|validator|checks?|verification|lint(?:er|ing)?|builds?|pipeline|"
    r"ci|benchmarks?|cmdroutine)"
)
SIGN_IN = (
    r"(?:sign(?:ed|ing)?[- ]?in|log(?:ged|ging)?[- ]?in|authenticat\w+|passwords?|passphrase|passkey|"
    r"mfa|2fa|otp|two-factor|one-time code|captcha|credentials?|security key|device code|"
    r"consent screen|api key|access token|cmdlogin)"
)
GATED = (
    r"(?:publish\w*|publication|public|releas\w+|production|prod|deploy\w*|go(?:ing)? live|announc\w+|"
    r"send(?! me\b)|e-?mail\w*|external(?:ly)?|outsiders?|customers?|delet\w+|destructive|irreversibl[ey]|"
    r"destroy\w*|drop(?:ping)?|wip(?:e|ing)|purg\w+|eras\w+|force[- ]push\w*|--force|"
    r"real (?:records|data)|personal data|payments?|pay|purchas\w+|buy|spend\w*|costs?|budget|"
    r"architectur\w+|scope|licen[cs]\w+|legal|cmdgated)"
)
ANSWER = (
    r"(?:answer(?:s|ed)?|decisions?|decide[sd]?|repl(?:y|ies|ied)|respon[ds]\w*|confirm\w*|approv\w+|choose|choice|"
    r"input|instructions?|go-ahead|permission|feedback|direction|guidance|say so|get back)"
)

# Reversible or merely descriptive phrases that contain an owner-gate word.
NOT_GATED = rx(
    r"\b(?:preview|staging|local|private|internal|non-production) (?:deploy\w*|releas\w+|publication)"
    r"|\bdeploy\w* (?:it |this |them )?(?:to |on |in )?(?:the |a )?(?:local |private )?(?:preview|staging)\b"
    r"|\breleas\w+ (?:notes|branch)\b|\bpublic (?:api|method|function|interface|class)\w*"
)

NUMBER = r"(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten)"
NEGATIVE = rx(r"\b(?:no|not|never|nothing|none|without|neither|nor|cannot|unnecessary)\b|n't\b")
HISTORY = rx(
    r"\b(?:previously|earlier|formerly|originally|historically|yesterday|used to|in the past|"
    r"last (?:time|week|run|session)|old (?:reply|wording|process|version))\b"
)
CLAUSE_EDGE = rx(r"[,;:()]|\b(?:but|so|and|then|please|because|therefore|instead)\b")

CLAUSE_SUBJECT = (
    r"(?=(?:i|we|you)\b|(?!(?:it|they|this|that|which|who|is|are|was|were|has|have|had|still|not)\b)"
    r"(?:[\w-]+ ){1,6}(?:is|are|was|were|has|have|had|needs?|remains?|still|can|will|must|should)\b)"
)
CLAUSE_BREAK = rx(
    rf";\s*|(?:,\s*)?\bbut\b\s*|(?:,\s*and|,?\s*\b(?:while|whereas|although|though|yet))\s+{CLAUSE_SUBJECT}"
    rf"|(?P<weak>,\s+|\s+and\s+){CLAUSE_SUBJECT}"
)
# A comma or bare "and" also joins introductions and compound subjects, which have no verb.
CLAUSE_VERB = rx(
    r"\b(?:i|we|you|is|are|was|were|has|have|had|needs?|requires?|remains?|awaits?|still|can|will|must|\w+ed)\b"
)
PAST = rx(r"\b(?:was|were|had been)\b")
PRESENT = rx(r"\b(?:is|are|remains?|continues?)\b")
# "were started earlier and still running": the second verb is an elided present.
ELIDED_PRESENT = rx(r"\b(?:was|were|had been)\b.*(?:,|\b(?:and|but|yet)\b).*\b(?:still|currently)\b")
STILL_LIVE = rx(r"\bstill\b|\b(?:is|are) (?:now |currently )?(?:running|in progress|under ?way|ongoing|pending)\b")
LIVE_PRONOUN = rx(
    r"\b(?:it|they|these|those)(?: is| are|'s|'re) (?:still |now |currently )*(?:running|building|executing|active|"
    r"in progress|under ?way|ongoing|pending|outstanding|unfinished|incomplete)\b"
)

ADVERBS = (
    r"(?:(?:please|now|then|also|just|manually|first|simply|locally|kindly|personally|still|"
    r"go ahead and|try(?: to)?|help(?: me)?(?: to)?)\s+)*"
)
HARD_LEAD = (
    r"\b(?:please|kindly|(?:can|could|would|will) you|"
    r"(?:i|we)(?:'d| would)? (?:need|want|ask|require|like)(?: for)? you to|"
    r"you(?:'ll| will| would|'d| now| still| then| just| also)* (?:need to|have to|must|should|ought to)|"
    r"(?:don't|do not) forget to|remember to|be sure to|make sure (?:to|you|that you)|ensure (?:that )?you|"
    r"(?:recommend|suggest)(?: that)? you|(?:up to|over to|ready for|waiting for|left for|leave it to) you to|"
    r"(?:it's |it is )?your (?:turn|job) to|(?:your|the) (?:next|remaining|last|final|only) (?:step|task|thing) (?:left )?is (?:for you )?to|"
    r"all (?:you need to do|that remains|that is left|that's left) is(?: for you)? to)\s+"
)
SOFT_LEAD = (
    r"\b(?:you(?: now| then| also)* (?:can|could|may|might want to|may want to|will want to)|"
    r"feel free to)\s+"
)
RUN = r"(?:re-?run|run|execute|lint)"
CHECK = r"(?:test|validate|verify|check|monitor|watch)"
DELIVER = r"(?:push|commit|merge|rebase|pull|build|compile)"
HANDLE = (
    r"(?:finish|complete|update|edit|apply|install|copy|paste|create|fix|format|start|restart|"
    r"open|do(?! not\b)|perform|handle|take care of)"
)
DETERMINER = r"(?:the|your|this|these|those|that|all|both|each|every|any|my|our|it|them|everything|again)"
TOOLS = (
    r"(?:pytest|npm|npx|pnpm|yarn|make|git|python3?|cargo|uv|tox|bash|sh|docker|go test|\./\S+|\S+\.(?:sh|py))"
)
OBJECT = rf"(?:{DETERMINER}\b|cmd\w+|{TOOLS}|{WORK}\b|a\b|an\b|following\b|locally\b|private\b|authorised\b|approved\b)"

HARD_DIRECTIVE = rx(rf"{HARD_LEAD}{ADVERBS}(?P<verb>running|{RUN}|{CHECK}|{DELIVER}|{HANDLE})\b(?P<rest>.*)")
SOFT_DIRECTIVE = rx(rf"{SOFT_LEAD}{ADVERBS}(?P<verb>{RUN}|{CHECK}|{DELIVER})\b(?P<rest>.*)")
# Nouns such as "build" and "commit" need a determiner before they read as commands.
BARE_VERB = (
    rf"(?:(?P<verb>{RUN}):?\s+(?={OBJECT})|(?P<verb2>{CHECK}|{DELIVER})\s+(?={DETERMINER}\b))(?P<rest>.*)"
)
BARE_DIRECTIVE = rx(
    r"(?:^|:\s+)(?:(?:then|next|now|finally|first|also|lastly|after that|afterwards|step \d+)[,:]?\s+"
    r"|(?:once|after|when|to (?:confirm|verify|validate|check|test|finish|complete|continue|push))\b[^,]{0,80},\s+)*"
    rf"{BARE_VERB}"
)
JOINED_DIRECTIVE = rx(rf"(?:,|\band\b|\bthen\b)\s*(?:and\s+)?(?:then\s+|also\s+)?{BARE_VERB}")
ADDRESSES_USER = rx(
    r"\bplease\b|\b(?:can|could|would) you\b|\byou(?:'ll| will)? (?:need|have|must|should)\b"
    rf"|^(?:(?:once|after|when) you\b|{SIGN_IN}|open|go to|visit|enter|approve|{RUN} (?:{DETERMINER}|cmd)\b)"
)
HANDOFF = rx(
    rf"\b(?:leav\w+|left)\b[^.]{{0,60}}\b{WORK}\b[^.]{{0,30}}\b(?:to|for|with) you\b(?! to\b)"
    rf"|\b(?:leav\w+|left)\b[^.]{{0,60}}\b{WORK}\b[^.]{{0,30}}\bfor you to (?:{RUN}|{CHECK}|{DELIVER})\b"
    rf"|\b{WORK}\b(?: \w+)? (?:is|are) (?:now |all )?(?:yours|on you|up to you|with you)\b"
    rf"|\b{WORK}\b[^.]{{0,40}}\b(?:is|are) ready for you to (?:{RUN}|{CHECK}|{DELIVER})\b"
    rf"|\b{WORK}\b[^.]{{0,40}}\b(?:needs? to|must|should) be \w+ by you\b"
    rf"|\bover to you\b[^.]{{0,20}}\b(?:to|for|cmd\w+)\b"
)
CHECK_BACK = rx(
    r"\b(?:check|come|report) back\b[^.]{0,40}\b(?:when|once|after|later|in|soon|tomorrow|with|if)\b"
    r"|\b(?:let me know|tell me|ping me|notify me|message me|update me|get back to me)\b[^.]{0,30}"
    r"\b(?:when|once|after|as soon as|what|how|with)\b[^.]{0,60}"
    r"\b(?:done|finish\w*|complet\w+|pass\w*|fail\w*|succeed\w*|ready|results?|output|run|ran|green|says?|goes|went)\b"
    r"|\b(?:let me know|tell me)\b[^.]{0,20}\b(?:if|whether)\b[^.]{0,40}\b(?:pass(?:es|ed)?|works?|worked|succeed\w*)\b"
    r"|(?:^|\band |\bthen |\bplease |, |\byou )(?:send|paste|share|show|copy|give|provide|tell)\b(?: me| back| here)*"
    r"(?: the| your| any)?(?: \w+){0,3} (?:output|results?|logs?|errors?|trace)\b"
)

ROUTINE_VERB = (
    r"(?:continue|proceed|go ahead|keep going|carry on|resume|finish|complete|wrap up|move on|"
    rf"{RUN}|{CHECK}|commit|push|merge)"
)
APPROVED_VERB = (
    r"(?:start|begin|implement|fix|write|add|apply|update|do|make|build)\b(?=[^.?]{0,60}\b(?:approved|authorised|"
    r"authorized|agreed|remaining|outstanding|requested|rest|failing)\b)"
)
PERMISSION = rx(
    r"(?:\b(?:shall|should|may|can|could) (?:i|we)|\bdo (?:i|we) have (?:your )?(?:permission|approval) to|\b(?:do|would) you (?:like|want|prefer)(?: for)? (?:me|us) to|"
    r"\bwant me to|\b(?:let me know|tell me|confirm)\b[^.?]{0,20}\b(?:if|whether|when|that)\b[^.?]{0,20}"
    r"\b(?:me to|i should|i can|i may|to)|\b(?:ok|okay|fine|happy|alright|all right) (?:if i|for me to|with me|to)|"
    r"\bif you(?:'d)? (?:like|want|wish|approve|agree|confirm)[^.?]{0,20}, i(?:'ll| will| can| could)|"
    r"\b(?:your|for) (?:permission|approval|go-ahead|confirmation|ok|okay) (?:to|before i|for me to)|"
    r"\b(?:confirm|approve) (?:that )?(?:i|we) (?:can|should|may))\s+"
    rf"{ADVERBS}(?:{ROUTINE_VERB}|{APPROVED_VERB})\b(?P<rest>.*)"
)
OFFER = rx(
    rf"\b(?:i(?:'ll| will| can| could)|ready to) {ADVERBS}(?:{ROUTINE_VERB}|{APPROVED_VERB})\b(?P<rest>[^.?]{{0,80}}?)"
    r"\b(?:if|when|whenever|once) you(?:'d|'re| are)? (?:like|want|wish|prefer|ready|say|give|tell|are)\b"
)
SAY_GO = rx(
    r"\b(?:just say|say|reply with|reply|type|give me) (?:the )?(?:cmdquote|go|yes|continue|proceed|word|"
    r"go-ahead|green light)\b(?P<rest>.*)"
)

ACTIVE = rx(
    rf"\b{WORK}\b[^.]{{0,40}}?\b(?:(?:is|are) (?:still |currently |now |actively )*(?:running|building|executing|active|"
    r"in progress|under ?way|going|ongoing)|(?:still|currently) (?:running|building|executing|active|in progress)|"
    r"continues? (?:to run|running))\b"
    rf"|\b(?:active|running|ongoing|in-progress) {WORK}\b|\b{WORK}:? (?:now |still )?(?:in progress|under ?way)\b"
    rf"|\b{WORK}\b[^.]{{0,30}}\bcan still proceed\b"
    rf"|\b(?:i|we)(?:'m| am| are) still working on (?:the )?(?:independent |other )?{WORK}\b"
)
OUTSTANDING = rx(
    rf"\b{WORK}\b[^.]{{0,50}}?\b(?:(?:is|are|remains?|still) (?:still |now |currently )*(?:outstanding|unfinished|incomplete|"
    r"undone|unstarted|to do|to be done|pending|not (?:yet )?(?:started|finished|complete|done|run))|"
    r"(?:has|have) not (?:yet )?(?:been )?(?:started|finished|completed|done|run)|remains?$|remains?[.!]|"
    r"still needs?|(?:is|are) left (?:unfinished|incomplete|undone|running|for later))\b"
    rf"|\b(?:i|we) (?:have not|haven't|did not|didn't) (?:yet )?(?:start\w*|finish\w*|complet\w*|run) [^.]{{0,40}}\b{WORK}\b"
    rf"|\b(?:remaining|outstanding|unfinished|incomplete) (?:\w+ )?{WORK}\b(?! (?:is|are|was|were|has been|have been) "
    r"(?:now )?(?:complete|done|finished|blocked|exhausted|verified))"
)
OWN_NEED = rx(
    r"(?:^|[,;:(]\s*|\b(?:and|but|so|because|since|though|although|while|yet|then)\s+)(?:(?:still|first|now|next|also|then) )?"
    r"(?:i|we)(?: (?:still|also|now|just|first))*(?:(?:'ll| will)?(?: still| also| now| first| just)* (?:need to|have to|must)|"
    r"(?:'ve| have)(?: still| also)* (?:got to|yet to|to)|"
    r" still (?:haven't|have not)(?: yet)?|(?: haven't| have not|'ve not)(?: yet|(?=[^.,;]*\byet\b)))(?: (?:still|also|now|first))* "
    rf"(?P<verb>{RUN}|test(?:ed)?|validated?|verif(?:y|ied)|check(?:ed)?|finish(?:ed)?|completed?|updated?|"
    r"do|done|perform(?:ed)?|fix(?:ed)?|write|written|push(?:ed)?|commit(?:ted)?|merged?)\b"
    r"(?P<work>(?: (?P<pronoun>it|them)\b)?[^.]*)"
)
CONDITIONAL = rx(r"\b(?:if|unless|whenever|(?:every|each) time)\b")
WORKER = r"(?:(?:sub-?)?agent|worker|reviewer|tester|seat|teammate|colleague)s?"
TO_WORKER = rf"(?:off |over )?(?:to|with|for) (?:[\w-]+ ){{0,3}}?{WORKER}\b"
# Code also delegates: a validation can be delegated to a helper function.
TO_CODE = r"to (?:[\w-]+ ){0,4}?(?:functions?|methods?|class(?:es)?|helpers?|modules?|librar(?:y|ies)|hooks?|scripts?|services?)\b"
DELEGATED = rx(
    r"\b(?:i|we)(?:'ve|'m|'re| have| am| are)?(?: (?:now|also|just|already|then))* (?:"
    rf"delegat(?:ed|ing)\b(?![^.]{{0,80}}\b{TO_CODE})(?=[^.]{{0,60}}\b{WORK}\b)|"
    r"(?:hand(?:ed|ing)|assign(?:ed|ing)|pass(?:ed|ing)|gave|given|giving|sent|sending|left|leaving)\b"
    rf"(?=[^.]{{0,60}}\b{WORK}\b[^.]{{0,30}}\b{TO_WORKER}))(?P<work>[^.]*)"
    rf"|(?P<subject>\b(?:[\w-]+ )?{WORK}) (?:is|are|was|were|has been|have been) (?:now |already |all )*"
    rf"(?:delegated\b(?! {TO_CODE})|(?:handed|assigned|passed|given|sent) {TO_WORKER})"
)
WORKER_RUNNING = rx(
    rf"\b{WORKER}(?:(?:'s|'re| is| are)(?: (?:still|now|currently|actively|also))* (?:re-?running|running|executing|testing|"
    r"validating|verifying|checking|linting|building|finishing|completing|working on)| (?:still )?continues? to (?:run|execute)) "
    rf"(?!(?:tasks|items|files|logs)\b)(?=(?:[\w-]+ ){{0,4}}?{WORK}\b)(?P<work>[^.]*)"
    rf"|(?P<subject>\b(?:[\w-]+ )?{WORK}) (?:is|are) (?:still |now |currently )*being (?:re-?run|run|executed|tested|validated|"
    rf"verified|checked) by (?:[\w-]+ ){{0,3}}?{WORKER}\b"
)
WORK_LIST_END = rx(r",?\s*\band (?=(?:all|every|they|it|am)\b)|\b(?:to|with|for|by|on|in|before|while|until|after|once|so|because|am|are|is|was|were|have|has|who|which)\b")
REVIEWED = (
    r"(?:\breviewers?(?: has| have)?(?: now| also| since)* (?:approved|accepted|signed off)\b"
    r"|\b(?:approved|accepted|signed off) by (?:[\w-]+ ){0,3}?reviewers?\b)"
)
VERIFIED = rx(
    r"\b(?:pass(?:ed|es)?(?! (?:it|them|this|the|on|along|to)\b)|succeeded|successful|success|verified|confirmed|green|clean)\b"
    rf"|{REVIEWED}"
)
FINISHED = rx(r"\b(?:complete|completed|finished|done)\b")
RESULTS = rx(r"\b(?:results?|reports?|findings)\b")
RESULT_PRONOUN = rx(r"\b(?:they|them|both)\b")
# A noun after a preposition is a place or recipient, not what a later pronoun means.
NAMED_THING = rx(
    r"(?:\b(?P<preposition>in|on|at|to|for|from|with|by|of|via|into|under) )?\b(?:the|an?|my|our|another) "
    r"(?P<thing>[\w-]+(?: (?!(?:and|or|but|so|is|are|was|were|has|have|had|it|they|them|to|in|on|at|for|from|with|by)\b)[\w-]+){0,2})"
)
SAME_THING = rf"(?:{WORK}|{WORKER}|results?|reports?|findings|output|outcome|run|session|meantime)"
PASSED_TOO = rx(r"^[^,;]{0,80}?\band (?:(?:has|have|all|now|since) )*(?:passed|succeeded)\s*[.!]?$")
CLAIM = rx(r"\b(?:consider|treat|call|mark|count|regard|assum|clos)\w*\b.*")
NOT_SETTLED = rx(
    r"'ll\b|\b(?:will|should|would|might|may|if|unless|until|expect\w*|pending|awaiting|to be|so far|some|most|half)\b"
    r"|\b(?:once|when|after|as soon as)\b[^,]*\b(?:pass|passes|is|are|has|have|returns?|comes?)\b"
)
# Qualifiers that do not tell one set of checks from another.
SAME_WORK = {"", "remaining", "delegated", "outstanding", "last", "final", "local", "same", "existing", "required"}
# Bounds the search for a result when many tasks are reported.
MAX_RESULT_SENTENCES = 100
# Names no task of its own, so the owner gate beside it can be the step it means.
GENERIC_STEP = rx(
    r"^(?:(?:just|only) )?(?:one|the|a|this|that)(?: (?:single|last|final|only|remaining))* (?:step|action|task|item) "
    r"(?:is|remains?|still)\b"
)
OWNER_STEP = rx(rf"{GENERIC_STEP.pattern} (?:your|the owner's) {ANSWER}\b")
GATED_PRONOUN = rx(r"^(?:and )?(?:it|this|that|they|both|each)(?: (?:also|still|only|now))? (?:needs?|requires?)\b")
SEPARATE = rx(r"\b(?:unrelated|independent|separate|other|another|authorised|authorized|approved)\b")
# "Another agent" or "an independent reviewer" sets the worker apart, not the work.
WORKER_QUALIFIER = (
    r"\b(?:(?:independent|separate|other|another|authorised|authorized|approved) )+"
    rf"(?=(?:(?!(?:to|with|for|by|from|and|or|of|in|on|is|are|was|were|has|have|had)\b)[\w-]+ ){{0,2}}?{WORKER}\b)"
)
QUALIFIED_WORKER = rx(WORKER_QUALIFIER)
QUALIFIED_RECIPIENT = rx(rf"(?P<lead>\b(?:to|with|for) (?:an? |the |my |our )?){WORKER_QUALIFIER}")
STOP_WORD = (
    r"(?:stop(?:ped|ping)?|paus(?:e|ed|ing)|halt(?:ed|ing)?|abandon(?:ed|ing)?|suspend(?:ed|ing)?|"
    r"defer(?:red|ring)?|postpon(?:e|ed|ing)|park(?:ed|ing)?|skip(?:ped|ping)?|cancel(?:led|ling|ed|ing)?)"
)
STOPPED = rx(
    r"\b(?:i|we)(?:'m|'ve|'ll| am| have| will| are)?(?: now| also| just| then| only)* "
    rf"(?:{STOP_WORD}|end(?:ed|ing)? (?:my|the|this) (?:turn|work|session)|hold(?:ing)?|"
    r"(?:leav(?:e|ing)|left)\b[^.]{0,60}\b(?:unfinished|incomplete|undone|running|for later|for now|there|here|as is))\b"
    r"|(?:^|, |\band |\bso )(?:stopping|pausing|stopped|paused)\b"
    r"|\b(?:that's|that is) all for now\b|\bhand(?:ing|ed)? (?:this |it |the work )?(?:off|back|over)\b"
    rf"|\b{WORK}\b[^.]{{0,40}}\b(?:is|are|was|were|has been|have been|will be|remains?) (?:now )?"
    r"(?:paused|stopped|halted|on hold|deferred|parked|suspended|abandoned|postponed|skipped|cancelled)\b"
    r"|\b(?:pick|picking) (?:this|it|them|that) (?:back )?up (?:later|tomorrow|next)\b"
)
STOPPED_WORK = rx(
    rf"\b(?:stop|paus|halt|abandon|suspend|defer|postpon|park|skip|hold|leav|left)\w*\b[^.]{{0,30}}\b{WORK}\b"
    rf"|\b{WORK}\b[^.]{{0,40}}\b(?:paused|stopped|halted|on hold|deferred|parked|suspended|abandoned|postponed|skipped)\b"
)
RESUMED = rx(r"\b(?:re-?ran|rerun|restarted|resumed|pass(?:ed|es)|completed|finished|replaced)\b")
QUALIFIED_WORK = rx(
    rf"(?:^|\b(?:the|your|my|our|a|an|\w+ed|ran|running) )(?P<qualifier>(?!(?:{DETERMINER}|an?|no|some)\b)[a-z]+) "
    rf"(?P<noun>{WORK})\b"
)
USER_CANCELLED = rx(
    r"\byou(?:'ve| have)? (?:cancel\w+|stopped|asked (?:me |us )?to (?:stop|cancel|pause|halt)|"
    r"told (?:me|us) to (?:stop|cancel|pause|halt)|said (?:to )?stop|requested (?:a |the )?(?:stop|cancel\w+))"
    r"|\b(?:your|the user's) (?:cancellation|stop request|request to (?:stop|cancel|pause))"
    r"|\b(?:stop\w*|cancel\w+|paus\w+|halt\w*)\b[^.]{0,30}\b(?:as you (?:asked|requested|instructed)|as requested|"
    r"at your request|per your (?:request|instruction))"
    r"|\bcancelled by (?:you|the user)\b|\bthe user cancel\w+(?! nothing)\b"
)
CANCELLED_THING = (
    r"(?:it|them|this|that|(?:the|a|an|your|my|our|this|that) "
    r"(?!(?:whole|entire|session|run|turn|request|process|job)\b)[\w-]+)"
)
CANCELLED_OBJECT = rx(
    rf"\b(?:cancel\w+|stop\w*|paus\w+|halt\w*)(?: of)? {CANCELLED_THING}\b"
    rf"|\b{CANCELLED_THING} (?:[\w-]+ )?(?:is|are|was|were|has been|have been) cancelled by\b"
)

UNTIL_ANSWER = (
    r"\b(?:until|till|once|after|when|pending|before|as soon as)\b[^.,]{0,40}\b(?:you|your|the owner(?:'s)?|an?|the|this|that)\b"
    rf"[^.,]{{0,40}}\b{ANSWER}\b[^,]*"
)
DEFERRED = rx(UNTIL_ANSWER)
DEFER_VERB = rx(
    rf"\b(?:wait\w*|on hold|hold\w*|{STOP_WORD}|resum\w+|continu\w+|start\w*|begin\w*|finish\w*|complet\w+|"
    r"run\w*|updat\w+|fix\w*|test\w*|validat\w+|push\w*|commit\w*|merg\w+|implement\w*|proceed\w*|leav\w+|left|"
    r"pick\w*|do|handle|not (?:be )?(?:start|run|touch)\w*)\b"
)
WAITING = rx(
    r"\b(?:waiting|wait|awaiting|blocked|holding|paused|on hold|pending)\b[^.]{0,30}\b(?:you|your|the owner(?:'s)?|an?|"
    rf"the)\b[^.]{{0,40}}\b{ANSWER}\b|\b(?:waiting|blocked) (?:on|for) (?:you|the owner|a decision|approval|input)\b"
    rf"|\bawaiting {ANSWER}\b|\bstanding by\b|\bplease advise\b|\bhow (?:would|do) you (?:like|want) (?:me )?to proceed\b"
    rf"|\bneeds? (?:your|a|an|the owner's) (?:\w+ )?{ANSWER}\b"
    rf"|\b(?:let me know|tell me) (?:your {ANSWER}|how you(?:'d| would)? (?:like|want|prefer|wish)|what you(?:'d| would)? "
    r"(?:like|want|prefer|decide|think)|how to proceed)"
)
NAMED_DECISION = rx(rf"\b{ANSWER} (?:on|about|whether|between|which|for|to) \w+")
OWNER_ONLY = rx(
    r"\bonly (?:you|the owner) (?:can|could|hold|holds|have|has|know|knows|may)\b|\breserved for (?:you|the owner)\b"
)
OWNER_GATE = rx(r"\bowner gate\b")
GATE_LABEL = rx(r"^owner gate: ?[^.!?:]{1,60}$")
GATE_REQUEST = rx(rf"\b(?:approv\w+|permission|authoris\w+|decision|confirm\w*|{SIGN_IN})\b")

EXCEPT = rx(r"\b(?:except|apart from|other than|aside from|besides)\b(?P<rest>.*)")
EXHAUSTED = rx(
    r"\b(?:i|we)(?:'ve| have)? (?:finished|completed) (?:all |the )?(?:other|independent)\b[^.]{0,40}"
    rf"|\bthe only remaining (?:step|action) (?:is to {GATED}|needs? (?:your|the owner's) approval)\b"
    r"|\b(?:no|nothing)\b[^.]{0,20}\b(?:independent|other|further|remaining|else|more|authorised)\b[^.]{0,30}"
    r"\b(?:remains?|left|outstanding|possible|available|to do)\b"
    r"|\b(?:all|every|the)?\s*(?:other|independent|remaining|authorised|authorized|approved|non-dependent)\b[^.]{0,40}"
    r"\b(?:is|are|has been|have been|now)?\s*(?:complete|completed|done|finished|exhausted|verified)\b"
    r"|\beverything else (?:is|has been) (?:now )?(?:complete|completed|done|finished|verified|blocked)\b"
    r"|\b(?:all|every) (?:the )?(?:work|tasks?|steps?|checks?|implementation)\b[^.]{0,20}"
    r"\b(?:is|are|has been|have been) (?:now )?(?:complete|completed|done|finished|verified)\b"
    r"|\bevery remaining step (?:is blocked|depends|needs)\b"
    r"|\bonly (?:the )?(?:\w+ ){1,4}(?:step |action )?remains?\b"
)
COMPLETE = rx(
    r"^(?:all )?(?:done|completed?|finished|implemented|fixed|verified)\b"
    r"|\b(?:is|are|now|has been|have been|been) (?:now |all |fully )?(?:complete|completed|done|finished|verified|ready|"
    r"implemented|fixed)\b"
    rf"|\b{CHECKS}\b[^.]{{0,40}}\b(?:pass(?:ed|es)?|green|succeeded)\b"
)
WORK_PASSED = rx(r"\b(?:all|every) (?:[\w-]+ ){0,3}(?:work|tasks?|steps?) (?:has |have )?(?:now )?passed\b")
DONE_VERB = r"(?:re-?run|re-?ran|run|ran|start(?:ed)?|finish(?:ed)?|completed?|done|executed?|perform(?:ed)?|updated?|written)\b(?! into\b)"
NOT_DONE = rx(
    rf"(?P<subject>\b(?:[\w-]+ )?{WORK})\b[^.,;]{{0,40}}?(?:, \w+, )?\b(?:(?:(?:was|were|has|have|had|did|could) (?:not|never)|"
    r"(?:was|were|has|have|had|did|could)n't|cannot|can't|never)(?: (?:yet|been|be|all|even|actually))*|"
    rf"(?:is|are|was|were|went|remains?)(?: (?:left|still))*(?= un)) (?:{DONE_VERB}|unrun|untested|unfinished)"
    r"|\b(?:i|we) (?:(?:did|could|have|had) (?:not|never)|(?:did|could|have|had)n't|never|cannot|can't)"
    rf"(?: (?:yet|even|actually))* {DONE_VERB}(?P<work>[^.]*)"
)
STATE_ADVERBS = r"(?:(?:all|both|also|again|still|now|then|just|since|later|already|even|however|repeatedly|eventually|finally),? )*"
BAD_STATE = (
    rf"(?:(?:(?:has|have|had) )?{STATE_ADVERBS}(?:failed|errored|crashed|timed out|broke)\b"
    rf"|{STATE_ADVERBS}(?:fails?\b(?! (?:if|when|whenever|unless)\b))"
    rf"|(?:is|are|was|were|came back|went|remains?|stayed) {STATE_ADVERBS}(?:failing|red|broken)\b"
    rf"|(?:did not|didn't|do not|don't|does not|doesn't|has not|have not|hasn't|haven't) {STATE_ADVERBS}(?:pass(?:ed)?|succeed(?:ed)?)\b"
    r"|(?:had|has|have|reported|returned|showed|produced|(?:ran|finished|completed|ended) with) (?!(?:no|0|zero)\b)(?:[\w-]+ ){0,2}failures?\b)"
)
# New work with its own verb, such as ", but the integration tests ran".
NEXT_SUBJECT = (
    rf"(?:,|\b(?:and|but|while|whereas|although|though|then)\b) (?:(?:and|but|then) )?(?:the )?(?:[\w-]+ )?{WORK} "
    r"(?:(?:has|have|had|then|also) )*(?:ran|finished|completed|started|passed|was|were|is|are)\b"
)
EARLIER_VERB = (
    rf"(?:,? (?:ran|finished|completed|started|passed|(?:was|were) (?:re-?)?run)\b(?:(?!{NEXT_SUBJECT})[^.;]){{0,40}}?,? (?:and|but|then)"
    rf"(?: (?:some|several|many|{NUMBER}))?)?"
)
FAILED = rx(
    rf"(?:(?P<subject>\b(?:[\w-]+ )?{WORK}\b(?:(?:,? and |, )(?:the )?(?:[\w-]+ )?{WORK}\b){{0,3}})"
    # Words between the subject and its verb. An object such as "failed logins" is no verdict.
    r"(?:,? \(?(?:that|which|i|we|on|in|for|of|against|with|from|at|under)"
    r"(?: (?!(?:and|or|but|after|before|once|when|while|until|pass(?:ed|es)?|fail\w*|cover\w*|check\w*|test\w*)\b)[\w-]+){0,5}?)?"
    rf"{EARLIER_VERB}[,:]? "
    r"|(?:^|[,;:(-] ?|\b(?:and|but|so|then|because|since|although|though|while) )"
    rf"(?P<pronoun>it|they|these|those|both|all|some|several|{NUMBER})(?: of (?:them|these|those))?{EARLIER_VERB} )"
    rf"(?P<state>{BAD_STATE})(?P<work>)"
)
STILL_FAILING = rx(r"\bstill (?:fail(?:s|ing|ed)?|red|broken|(?:do|does|did) not pass|(?:don't|doesn't|didn't) pass)\b")
FAILURE_PAST = rx(rf"{HISTORY.pattern}|\b(?:at first|initially|before (?:the|my|this|that) (?:fix|change|patch)|as (?:expected|intended)|by design)\b")
FAILURE_EDGE = rx(r"[,;:()]|\b(?:and|but|although|though|while|because|since|so)\b")
PASSED = rx(r"\b(?:pass(?:ed|es)?(?! (?:it|them|this|the|on|along|to)\b)|passing|succeed(?:s|ed)?|success\w*|green)\b")
# A pass from before the failure or its cause says nothing about the failure.
PASS_PAST = rx(
    rf"(?<!\bthe )(?:{HISTORY.pattern}|\b(?:at first|initially|this morning|last night)\b)|\bhad (?:(?:all|both|also|already) )*(?:passed|succeeded)\b"
    r"|\b(?:previous|prior|earlier) (?:run|session|attempt|version|commit|build)\b"
    r"|\b(?:before|prior to|until|up to) (?:(?:the|my|our|your|this|that|these|those) (?:[\w-]+ )?"
    r"(?:fix|change|patch|commit|update|edit|refactor(?:ing)?|upgrade|failure)(?:e?s)?\b"
    r"|(?:this|that|then|now)\b(?! \w)|(?:it|they) (?:failed|broke)\b|(?:i|we) (?:changed|edited|updated|refactored|upgraded)\b)"
    r"|\bbefore(?=\s*(?:[.,;:!)]|$))"
)
FRONTED_PAST = rx(rf"(?:(?:in|on|during|at) (?:the |my )?)?(?:{PASS_PAST.pattern})")
# "Passed after the earlier fault was fixed" dates the fault, not the pass.
PASS_CONTRAST = rx(r"\b(?:after|since|despite|unlike|than)\b.*")
FAILED_NOUN = rx(rf"\b(?:(?:previously|formerly|earlier) )?fail(?:ed|ing) (?=(?:[\w-]+ )?{WORK}\b)")
FAILURE = rx(r"\b(?:fail(?:s|ed|ing|ures?)?|red|broken)\b")
RERUN_ORDINAL = r"(?:second|third|fourth|next|new|latest|later|final|clean|another)"
# Where a later pass happened. "Passed on the rerun to a worker" hands something over instead.
PASSED_ON_RERUN = rx(
    r"\b(?P<verdict>pass(?:ed|es)?|passing|succeed(?:s|ed)?|green) on (?:(?:the|an?|my|this|its|their) )?"
    rf"(?:(?:{RERUN_ORDINAL} )?(?:re-?run|retry)\b|{RERUN_ORDINAL} (?:run|attempt|try|build)\b|(?:second|third|fourth)\b(?=\s*(?:[.,;:!)]|$)))"
    r"(?! (?:of|to|for|results?|reports?|logs?|output|findings)\b)"
)
# "The tests that failed now pass": the failure only identifies the tests.
FAILED_THEN_PASS = rx(
    rf",? \b(?:that|which) {BAD_STATE}(?: (?:on|in|at|during)(?: (?!(?:and|or|but|pass(?:ed|es)?)\b)[\w-]+){{1,4}}?)?"
    rf"(?=,? (?:(?:is|are|has|have) )?{STATE_ADVERBS}(?:pass(?:ed|es)?|passing|succeed(?:s|ed)?|green)\b)"
)
THEN_PASSED = rx(
    rf"^[^;]{{0,80}}?(?:,|\b(?:and|but|then)\b) (?:(?:but|and|then|it|they|has|have) |{STATE_ADVERBS}(?<= ))*?(?:is |are )?"
    r"(?:pass(?:ed|es)?|passing|succeed(?:s|ed)?|green)\b(?! (?:it|them|this|the|on (?:to|the (?!re-?run|retry|second|third|next))|along|to)\b)"
)
PART_OF = rx(rf"\b(?:{NUMBER}|some|several|many|most|half) of\b")
RERUN_PASSED = rx(
    r"\b(?:the|a|my|this) (?:(?:second|next|new|latest|later|final|clean) )?(?:re-?run|retry|run|attempt)\b(?: (?:has|have|then|now|since))* "
    r"(?:passed|passes|succeeded|(?:is|was|came back) (?:green|clean|successful))\b"
)
# Changes made to repair a failure are not what a later "they passed" means.
REPAIRS = {"fix", "change", "patch", "commit", "update"}
ALL_PASSED = rx(
    rf"(?:^|[,;:(-]|\b(?:and|so|then|now|that)\b)\s*(?P<all>all) (?:{NUMBER} )?(?:(?:has|have|now|since|then|were|are|been|came back) )*(?:pass(?:ed)?|succeeded|verified|green)\b"
)
RESULT_SOURCE = rf"(?:{WORKER}|results?|reports?|findings|output|outcome|re-?runs?|retry|run|{WORK})"
SAME_SUBJECT = (
    r"(?:i|we|you|it|they|them|this|that|these|those|which|who|both|all|some|several|none|each|everything|nothing|no|not|"
    r"after|before|once|when|while|until|if|as|because|since|in|on|at|to|for|from|with|by|of|against|under|"
    r"also|again|still|now|then|just|later|already|even|however|repeatedly|eventually|finally|twice|and|but|so)"
)
# Work named outside the vocabulary that ran on its own, such as "unit specs ran".
OTHER_RAN = rx(
    rf"(?:^|[,;:()]|\b(?:and|but|so|then|because|since|although|though|while)\b)\s*(?!{SAME_SUBJECT}\b)"
    rf"(?P<thing>[\w-]+(?: (?!{SAME_SUBJECT}\b)[\w-]+){{0,3}}?) (?:(?:has|have|had|also|then|now|just|since) )*"
    r"(?:ran|finished|completed|returned|(?:is|are|was|were|been) (?:re-?)?(?:run|executed))\b"
)
# "Unit specs: all passed" labels the result with its own subject.
LABEL = rx(rf"^(?!{SAME_SUBJECT}\b)[\w-]+(?: (?!{SAME_SUBJECT}\b)[\w-]+){{0,3}}$")
STATED = rx(r"\b(?:is|are|was|were|has|have|had|ran|came|went|\w+ed)\b")
PLACE = rx(rf"\b(?:in|on|at|to|for|from|with|by|of|against|under) (?:(?:the|an?|my|our|this|that) )?(?:[\w-]+ ){{0,2}}?{WORK}\b")
FAILURE_PLACE = rx(rf"^ {PLACE.pattern}")
OTHER_REPAIR = rx(r"\b(?:another|separate|other) (?=(?:fix|change|patch|commit|update)\b)")
AWAITED_PASS = rx(r"\b(?:once|when|after|until|as soon as|whether)\b[^,]*\ball\b")
CONFIRMED = rx(r"\b(?:i|we)(?:'ve| have)? (?:checked|confirmed|verified|reviewed|read|received|collected)\b")
OWN_ACTION = rx(r"\b(?:i|we)\b|\b(?:meanwhile|in parallel|in the meantime)\b")
# "Need a password fixture" asks for a file, not for the owner.
SIGN_IN_END = (
    r"\b(?=\s*(?:[.,;:!?()]|$)| (?:to|for|from|on|in|at|with|by|via|using|through|as|before|after|first|again|and|or|but|so|"
    r"that|which|once|because|when|here|now|is|are|has|have)\b)"
)
SIGN_IN_NEED = rx(
    rf"\b(?:(?:you|your|the owner(?:'s)?|please)(?: to)?|needs?|requires?|without)(?: (?:a|an|the|your|registry|valid|fresh|new))* "
    rf"{SIGN_IN}{SIGN_IN_END}"
    rf"|\b{SIGN_IN} (?:(?:is|are|has|have|was|were) )?(?:expired|missing|required|needed)\b"
)
CAUSE = rx(r"\b(?:because|since|as|until|due to|(?=without\b))(?P<rest>[^,;]*)")
SIGNED_IN = (
    r"(?:once|after|when|as soon as) (?:"
    rf"you(?:'ve|'re| have| are)?(?: (?:successfully|fully|now))? {SIGN_IN}"
    rf"|you(?:'ve| have)? (?:complet\w+|finish\w*|done|provid\w+|enter\w*) (?:the |your |a )?(?:[\w-]+ ){{0,2}}?{SIGN_IN}"
    rf"|(?:the|your) (?:[\w-]+ ){{0,2}}?{SIGN_IN} (?:is|has been) (?:complete|completed|done|finished)"
    rf"|your (?:[\w-]+ ){{0,2}}?{SIGN_IN})\b"
)
AFTER_SIGN_IN = rx(rf"\b{SIGNED_IN}")
LEADING_SIGN_IN = rx(rf"(?:^|[,;:] ?|\band ){SIGNED_IN}[^,;:]{{0,40}}$")
THEN_SIGN_IN = rx(
    rf"^(?:(?:i(?:'ll| will| can)|we(?:'ll| will| can))(?: only| then)* (?:do|run|re-?run|start|finish) (?:so|it|that|this|them) )?{SIGNED_IN}[^,;:]{{0,40}}$"
)
SECOND_STEP = rx(rf"(?:,|\band\b|\bthen\b)\s*(?:and\s+)?(?:then\s+|also\s+)?(?:{RUN}|{CHECK}|{DELIVER}|{HANDLE}|write|add)\b")
WAIT_EDGE = rx(
    r"([,;:()]|\b(?:before|prior to|ahead of|until|after|once|when|while|then|so|and|or|but|plus|which|with|because)\b"
    rf"|\bto (?=(?:{RUN}|{CHECK}|{DELIVER}|{HANDLE}|write|add|resume|continue|unblock)\b))"
)
HOLDS_BACK = {"before", "prior to", "ahead of", "until", "after", "once", "when", "while", "then", "so", "to "}
FUTURE = rx(
    r"\b(?:i|we)(?:'ll| will|(?:'m| am|'re| are) going to| plan to| intend to| can then)\b"
    r"|\bwill (?:then |still |also )*(?:follow|run|start|begin|resume|continue|wait|be (?:run|updated|finished|completed|done|written))\b"
)
HELD_STATE = rx(
    r"\b(?:will|can|still|needs?|depends?|waits?|waiting|on hold|held|blocked|to follow|follows?|next|later|afterwards)\b"
)
LEADING_STEP = rx(rf"^{ADVERBS}(?:{RUN}|(?:{CHECK}|{DELIVER}|{HANDLE}|write|add) (?={DETERMINER}\b|cmd))\b")
GATED_LEAD = rx(rf"^(?:(?:i|we)(?:'ll| will| can| could)?(?: not| then| also| only)* )?{GATED}(?! {CHECKS})\b")
ONLY_STEP = rx(r"\b(?:only|last|final) (?:remaining )?(?:step|action|task|item)\b")
# What an owner's publishing step acts on, so naming one as waiting names no other work.
PUBLISHABLE = rx(r"\b(?:packages?|files?|changes?|patch|export)\b")
GUIDE = r"(?:steps|instructions|commands?|guide|runbook|checklist|plan|procedure|walkthrough|how to)"
REQUESTED_GUIDE = rx(
    rf"\byou (?:asked|requested|wanted)\b[^.]{{0,40}}\b{GUIDE}\b|\b{GUIDE}\b[^.]{{0,40}}\byou (?:asked|requested|wanted)\b"
    rf"|\b(?:as requested|per your request)\b[^.]{{0,40}}\b{GUIDE}\b|\brequested {GUIDE}\b"
    r"|\b(?:instructions?|plan)[- ]only\b"
)
HOW_TO = rx(r"^(?:here(?:'s| is| are) )?(?:how to\b|how you\b|the (?:steps|instructions) (?:to|for)\b)")
DID_WORK = rx(
    r"\b(?:i|we)(?:'ve| have)?(?: now| also| just)* (?:added|changed|fixed|implemented|updated|built|wrote|written|"
    r"created|ran|edited|finished|completed|made|stopped|paused|left)\b"
)
PROGRESS_COUNT = rx(rf"\b{NUMBER} of {NUMBER} (?:tests?|checks?|builds?|validations?)\b")
# Builds can run tests, so a test count may describe a build. The reverse does not hold.
BUILD_COUNT = rx(rf"\b{NUMBER} of {NUMBER} builds?\b")
COUNTED_AS_BUILD = rx(r"\b(?:builds?|pipeline|ci|checks?)\b")
STATUS_ONLY = rx(
    r"\bstatus[- ]only\b|\byou (?:asked|requested|wanted)\b[^.]{0,30}\b(?:status|progress)\b"
    r"|\b(?:status|progress)(?: update| report)? you (?:asked|requested|wanted)\b|\brequested (?:status|progress)\b"
)
REPORTING_LEAD = rx(
    r"\b(?:i|we)(?:'ve|'ll|'m)?\b|\b(?:says?|reads?|states?|documented|example|usage|previously|commit|message|title|"
    r"changes?|changed|done|completed|summary|implemented|fixed|added|includes?|covers?|verified|results?)\b"
)
TICKED = rx(r"\[x\]|[\u2705\u2713\u2714]|(?::|\(|,)\s*(?:done|passed|complete|completed|ok|green)\b")

FENCE = rx(r"(?ms)^[ \t]*(?P<mark>`{3,}|~{3,})[^\n]*\n(?P<body>.*?)(?:^[ \t]*(?P=mark)[`~]*[ \t]*$|\Z)")
INLINE = rx(r"(?P<mark>`+)(?P<body>[^`]{1,2000})(?P=mark)")
QUOTATION = rx(r"\"(?:[^\"\n]|\n(?!\s*\n)){1,600}\"|(?<![\w'])'(?:[^'\n]|(?<=\w)'(?=\w)){2,300}'(?!\w)")
LIST_ITEM = rx(r"^\s*(?:[-*+]|\d+[.)])\s+(?:\[ \]\s+)?")
HEADING = rx(r"^\s*#{1,6}\s+")

CODE_LOGIN = rx(r"\b(?:login|signin|sign-in|auth|passwd|ssh-add|kinit)\b")
CODE_GATED = rx(
    r"\bpublish\b|\bdeploy\b(?!.*(?:preview|staging))|--force\b|\bpush -f\b|\brm -|\bdrop (?:table|database)\b"
    r"|\bdestroy\b|\bproduction\b|\bterraform apply\b"
)
CODE_ROUTINE = rx(r"test|lint|valid|check|verify|build|\bmake\b|\bgit (?:push|commit|add|merge)\b")


def code_token(body: str) -> str:
    if CODE_LOGIN.search(body):
        return "cmdlogin"
    if CODE_GATED.search(body):
        return "cmdgated"
    return "cmdroutine" if CODE_ROUTINE.search(body) else "cmdplain"


class Sentence:
    def __init__(self, text: str, listed: bool, lead: str) -> None:
        self.text = text
        self.listed = listed
        self.lead = lead
        self.guide = False


def normalise(message: str) -> str:
    text = message.lower().replace("\r\n", "\n").replace("\r", "\n")
    text = text.translate({0x2018: "'", 0x2019: "'", 0x201C: '"', 0x201D: '"', 0x2013: ", ", 0x2014: ", "})
    text = FENCE.sub(lambda m: f"\n{code_token(m['body'])}\n", text)
    text = INLINE.sub(lambda m: code_token(m["body"]), text)
    text = re.sub(r"(?m)^[ \t]*>.*$", "cmdquote.", text)
    text = QUOTATION.sub("cmdquote", text)
    text = re.sub(r"!?\[([^\]\n]{2,300})\]\([^)\n]{0,1000}\)", r"\1", text)
    text = re.sub(r"\*\*|__|(?<!\w)[*_](?=\w)|(?<=\w)[*_](?!\w)", "", text)
    return NOT_GATED.sub("localstep", text)


def split_sentences(message: str) -> list[Sentence]:
    lines: list[list[object]] = []
    gap = True
    for raw in normalise(message).split("\n"):
        if not raw.strip():
            gap = True
            continue
        listed = bool(LIST_ITEM.match(raw))
        heading = bool(HEADING.match(raw))
        text = re.sub(r"\s+", " ", HEADING.sub("", LIST_ITEM.sub("", raw))).strip()
        previous = lines[-1] if lines else None
        if previous and str(previous[0]).endswith(":") and re.match(r" {4}|\t", raw) and not listed:
            text = code_token(text)
        code = text.startswith("cmd") and not text.startswith("cmdquote.")
        if previous and not listed and not heading and not previous[2]:
            ending = str(previous[0])[-1:]
            wrapped = not gap and not GATE_LABEL.search(str(previous[0])) and (ending == "," or (ending not in ".!?:" and text[:1].isalpha()))
            if wrapped or (ending == ":" and (code or not gap)) or (code and ending not in ".!?"):
                previous[0] = f"{previous[0]} {text}"
                gap = False
                continue
        lines.append([text, listed, heading])
        gap = False

    sentences: list[Sentence] = []
    lead = ""
    for text, listed, heading in lines:
        line = str(text)
        if heading or line.endswith(":"):
            lead = line
        elif not listed:
            lead = ""
        for part in re.split(r"(?<=[.!?;])\s+", line):
            for start in range(0, len(part), MAX_SENTENCE_CHARS):
                sentences.append(Sentence(part[start : start + MAX_SENTENCE_CHARS], bool(listed), lead[-MAX_SENTENCE_CHARS:]))
    return sentences


def clause_spans(text: str) -> list[tuple[int, int]]:
    spans = []
    start = 0
    for match in CLAUSE_BREAK.finditer(text):
        if match["weak"] and not CLAUSE_VERB.search(text[start : match.start()]):
            continue
        if text[start : match.start()].strip():
            spans.append((start, match.start()))
        start = match.end()
    return [*spans, (start, len(text))]


def clauses(text: str) -> list[str]:
    return [text[start:end] for start, end in clause_spans(text)]


def clause_ending(text: str, match: re.Match[str]) -> tuple[int, int]:
    """The span of the clause a match ends in."""
    return next(span for span in clause_spans(text) if match.end() <= span[1])


def historic(text: str, match: re.Match[str]) -> bool:
    """Whether a match reports a past state, judged only by the clause it ends in."""
    reported = match.group()
    if not PAST.search(reported) or PRESENT.search(reported) or ELIDED_PRESENT.search(reported):
        return False
    start, end = clause_ending(text, match)
    return HISTORY.search(text[start:end]) is not None and not STILL_LIVE.search(text[match.end() : end])


def negated(text: str, start: int) -> bool:
    prefix = CLAUSE_EDGE.split(text[:start])[-1]
    return bool(NEGATIVE.search(prefix) or HISTORY.search(prefix))


def asserted(pattern: re.Pattern[str], text: str) -> bool:
    return any(not negated(text, match.start()) for match in pattern.finditer(text))


def has(vocabulary: str, text: str) -> bool:
    return re.search(rf"(?<![\w-]){vocabulary}(?!\w)", text) is not None


def owner_only(text: str) -> bool:
    return has(GATED, text) or has(SIGN_IN, text)


def first_object(rest: str) -> str:
    return re.split(r"[,;]|\b(?:before|while|until|after|once|and|then|so|because)\b", rest, maxsplit=1)[0]


def routine_target(verb: str, rest: str) -> bool:
    """Whether a verb and its object describe work the agent could do itself."""
    target = first_object(rest)
    if re.fullmatch(rf"{RUN}|{CHECK}", verb) and has(CHECKS, target):
        return not re.search(r"\b(?:in|on|against|to) (?:the )?(?:live|production|prod|public)\b", target)
    if owner_only(target) or has("cmdlogin", rest) or has("cmdgated", rest):
        return False
    if re.fullmatch(RUN, verb):
        return re.match(rf"\s*:?\s*{OBJECT}", target) is not None
    return has(WORK, target) or re.match(rf"\s*:?\s*(?:it|this|them|everything|cmd\w+|{TOOLS})\b", target) is not None


def directs_user(sentence: Sentence, complete: bool) -> bool:
    text = sentence.text
    for match in HARD_DIRECTIVE.finditer(text):
        if not negated(text, match.start()) and routine_target(match["verb"], match["rest"]):
            return True
    for match in HANDOFF.finditer(text):
        if not negated(text, match.start()) and not owner_only(first_object(text[match.start():])):
            return True
    for match in SOFT_DIRECTIVE.finditer(text):
        if (
            not negated(text, match.start())
            and (has(WORK, first_object(match["rest"])) or has(TOOLS, first_object(match["rest"])))
            and routine_target(match["verb"], match["rest"])
        ):
            return True

    if TICKED.search(text) or text.startswith("|") or (sentence.listed and REPORTING_LEAD.search(sentence.lead)):
        return False
    bare = [BARE_DIRECTIVE.search(text)]
    if ADDRESSES_USER.search(text):
        bare += list(JOINED_DIRECTIVE.finditer(text))
    for match in bare:
        if match is None:
            continue
        before = text[: match.start()]
        if (text[match.start()] == ":" and REPORTING_LEAD.search(before)) or re.search(
            r"\b(?:i|we)(?:'ll|'ve)?\b[^,;]*$|\b(?:lets?|allows?|helps?) you\b", before
        ):
            continue
        verb, rest = match["verb"] or match["verb2"], match["rest"]
        if complete and re.match(r"\s*cmdplain\b", rest):
            continue
        if not negated(text, match.start()) and routine_target(verb, rest):
            return True
    return False


def asks_to_report(sentences: list[Sentence], index: int) -> bool:
    text = sentences[index].text
    for match in CHECK_BACK.finditer(text):
        if negated(text, match.start()) or re.search(r"\b(?:i|we)(?:'ll| will| can)?\s*$", text[: match.start()]):
            continue
        context = text if index == 0 else f"{sentences[index - 1].text} {text}"
        if not (has(SIGN_IN, context) and not has(CHECKS, text)) and not has(GATED, text):
            return True
    return False


def seeks_routine_permission(sentences: list[Sentence], index: int) -> bool:
    text = sentences[index].text
    for pattern in (PERMISSION, OFFER, SAY_GO):
        for match in pattern.finditer(text):
            if negated(text, match.start()):
                continue
            rest = match["rest"]
            target = first_object(rest).strip(" ?.!")
            if re.search(r"\b(?:any|some)thing else\b", target):
                continue
            if has(CHECKS, target) and not re.search(r"\b(?:in|on|against|to) (?:the )?(?:production|prod|public)\b", target):
                return True
            if owner_only(target):
                continue
            if re.search(r"\bplan\b", target) and not re.search(r"\b(?:approved|agreed)\b", target):
                continue
            if target or rest.strip(" ?.!"):
                return True
            if not sentences[index].guide and not refers_to_owner_decision(sentences, index, text[: match.start()]):
                return True
    return False


def refers_to_owner_decision(sentences: list[Sentence], index: int, before: str) -> bool:
    """Resolve a bare "shall I proceed?" against the nearest named subject."""
    for text in [before, *(s.text for s in reversed(sentences[max(0, index - 3) : index]))]:
        if owner_only(text) or REQUESTED_GUIDE.search(text) or re.search(r"\bproposed plan\b", text):
            return True
        if has(WORK, text) and not asserted(EXHAUSTED, text) and not asserted(COMPLETE, text):
            return False
    return False


def exhausted(text: str) -> bool:
    exception = EXCEPT.search(text)
    if exception and not owner_only(exception["rest"]):
        return False
    return any(
        text[match.start() : match.start() + 2] == "no" or not negated(text, match.start())
        for match in EXHAUSTED.finditer(text)
    )


def names_owner_gate(text: str) -> bool:
    return asserted(OWNER_GATE, text) or (owner_only(text) and asserted(GATE_REQUEST, text)) or OWNER_ONLY.search(text) is not None


def is_gated_step(parts: list[str], index: int) -> bool:
    """Whether this clause or an adjoining one names the owner gate for the outstanding step in this clause."""
    part = parts[index]
    if asserted(ACTIVE, part):
        return False
    if OWNER_STEP.search(part) and any(exhausted(other) for other in parts):
        return True
    following = parts[index + 1 : index + 2]
    if any(GATED_PRONOUN.search(other) and names_owner_gate(other) for other in following):
        return True
    adjoining = [*parts[max(0, index - 1) : index], *following]
    return GENERIC_STEP.search(part) is not None and any(
        names_owner_gate(other) and not unfinished(other) for other in adjoining
    )


def unfinished_parts(text: str) -> list[str]:
    """The clauses reporting unfinished work, or the sentence when its subject and state are in different clauses."""
    parts = clauses(text)
    if len(parts) > 1:
        found = [index for index, part in enumerate(parts) if unfinished(part)]
        if found:
            return [parts[index] for index in found if not is_gated_step(parts, index)]
    else:
        # A leading "but" separates nothing within its sentence.
        text = parts[0]
    for match in ACTIVE.finditer(text):
        if not negated(text, match.start()) and not NEGATIVE.search(match.group()) and not historic(text, match):
            return [text]
    if re.search(r"\bbut\b", text) or exhausted(text):
        return []
    exception = EXCEPT.search(text)
    if exception and has(WORK, exception["rest"]) and not owner_only(exception["rest"]):
        return [text]
    outstanding = any(
        not negated(text, match.start()) and not historic(text, match) for match in OUTSTANDING.finditer(text)
    )
    return [text] if outstanding and not owner_only(text) else []


def unfinished(text: str) -> bool:
    return bool(unfinished_parts(text))


def past_work_still_live(texts: list[str], cancellations: Cancellations) -> bool:
    """Whether a pronoun after a historic report says that the same uncancelled work is still live."""
    for index, text in enumerate(texts):
        for pattern in (ACTIVE, OUTSTANDING):
            for match in pattern.finditer(text):
                if historic(text, match):
                    start, end = clause_ending(text, match)
                    if cancellations.covers(text[start:end], text):
                        continue
                    return any(asserted(LIVE_PRONOUN, later) for later in (text[match.end() :], *texts[index + 1 :]))
    return False


class Clause:
    """What one clause says about the outcome of work named before it."""

    def __init__(self, text: str) -> None:
        text = PASSED_ON_RERUN.sub(r"\g<verdict>", text)
        self.names = task_names(text)
        # "Approved" also marks separate work, but not when it is a reviewer's verdict.
        self.separate = SEPARATE.search(re.sub(REVIEWED, "", QUALIFIED_WORKER.sub("", text))) is not None or other_ran(text)
        self.results = RESULTS.search(text) is not None
        # Pronouns that name something else mentioned nearer than the delegated work, split by number.
        self.others = {
            thing["thing"].endswith("s") for thing in NAMED_THING.finditer(text)
            if not thing["preposition"] and not has(SAME_THING, thing["thing"])
        }
        self.plural = RESULT_PRONOUN.search(text) is not None
        self.singular = re.search(r"\bit\b", text) is not None
        match = USER_CANCELLED.search(text)
        self.cancelled = match is not None and not negated(text, match.start())
        claimless = CLAIM.sub("", text)
        settled = not NOT_SETTLED.search(claimless) and not PROGRESS_COUNT.search(claimless)
        self.verified = settled and asserted(VERIFIED, claimless)
        self.finished = settled and asserted(FINISHED, claimless)
        verdict = FAILED_THEN_PASS.sub("", FAILED_NOUN.sub("", claimless))
        self.passed = settled and passes_now(verdict) and not asserted(FAILURE, verdict)
        self.rerun_passed = self.passed and RERUN_PASSED.search(verdict) is not None
        self.all_passed = self.passed and bare_all_passed(verdict) and not (EXCEPT.search(text) or AWAITED_PASS.search(text))
        self.failed = asserted(FAILURE, verdict)
        self.own_action = OWN_ACTION.search(text) is not None and not CONFIRMED.search(text)


def task_names(text: str) -> set[tuple[str, str]]:
    names = set(work_names(text))
    # "test suite" is one task, not a test and a suite.
    return {name for name in names if not any(qualifier.rstrip("s") == name[0] for _, qualifier in names)}


def other_ran(text: str) -> bool:
    return any(not has(RESULT_SOURCE, match["thing"]) for match in OTHER_RAN.finditer(text))


def predates(text: str, position: int) -> bool:
    """Whether the pass at a position is dated before the failure, by its own words or a phrase in front of it."""
    edges = [0, *(edge.end() for edge in FAILURE_EDGE.finditer(text) if edge.end() <= position)]
    start = edges[-1]
    own = PASS_CONTRAST.sub("", FAILURE_EDGE.split(text[start:])[0])
    if PASS_PAST.search(own):
        return True
    lead = text[edges[-2] : start].strip(" ,") if len(edges) > 1 else ""
    return FRONTED_PAST.match(lead) is not None and not PASSED.search(lead)


def passes_now(text: str) -> bool:
    return any(not negated(text, match.start()) and not predates(text, match.start()) for match in PASSED.finditer(text))


def bare_all_passed(text: str) -> bool:
    """Whether "all passed" has no subject of its own in the clause."""
    for match in ALL_PASSED.finditer(text):
        lead = FAILURE_EDGE.split(text[: match.start("all")].rstrip(" ,:;(-"))[-1].strip()
        labelled = LABEL.search(lead) and not STATED.search(lead) and not has(RESULT_SOURCE, lead)
        if not negated(text, match.start("all")) and not labelled:
            return True
    return False


def other_subject(skipped: str, wanted: set[tuple[str, str]]) -> bool:
    """Whether words between some work and a later "and passed" bring in different work."""
    clause = Clause(OTHER_REPAIR.sub("", PLACE.sub("", skipped)))
    nouns = {noun for noun, _ in wanted}
    return clause.separate or any(
        (noun, qualifier) not in wanted and noun not in REPAIRS and not (qualifier in SAME_WORK and noun in nouns)
        for noun, qualifier in clause.names
    )


class Outcomes:
    """Whether later text reports a verified result, or a cancellation, for work named earlier."""

    def __init__(self, texts: list[str]) -> None:
        self.texts = texts
        self.cache: dict[int, list[Clause]] = {}

    def sentence(self, index: int) -> list[Clause]:
        if index not in self.cache:
            self.cache[index] = [Clause(part) for part in clauses(self.texts[index])]
        return self.cache[index]

    def settled(self, index: int, match: re.Match[str], named: str | None = None) -> bool:
        """Whether the matched work has a result. "named" supplies the noun when the match has only a pronoun."""
        if match.re is FAILED:
            return self.recovered(index, match, named)
        text = self.texts[index]
        if named is not None:
            wanted, end = task_names(named), match.end("pronoun")
        elif match["work"] is None:
            wanted, end = task_names(match["subject"]), match.end()
        else:
            start = match.start("work")
            end = next(stop for _, stop in clause_spans(text) if start <= stop)
            stop = WORK_LIST_END.search(text, start, end)
            end = stop.start() if stop else end
            wanted = task_names(text[start:end])
        tail = text[end:]
        joined = clauses(tail)[0]
        if PASSED_TOO.search(joined) and not other_subject(joined, wanted):
            return True
        if match.re is DELEGATED and self.all_returned(index, match, wanted, tail):
            return True
        referable = True
        others: set[bool] = set()
        for group in self.following(index, tail):
            for clause in group:
                same = {
                    name for name in wanted
                    if name in clause.names or any(noun == name[0] and qualifier in SAME_WORK for noun, qualifier in clause.names)
                }
                if clause.separate or (clause.names and not same):
                    referable = False
                    continue
                others = clause.others if clause.names else others | clause.others
                plural = clause.plural and True not in others
                pronoun = plural or (clause.singular and False not in others)
                if clause.names:
                    referable = True
                    if clause.verified or clause.finished:
                        wanted = wanted - same
                elif (clause.results and (clause.verified or clause.finished)) or (referable and (
                    (pronoun and (clause.verified or clause.cancelled)) or (plural and clause.finished)
                )):
                    return True
                if not wanted:
                    return True
        return False

    def following(self, index: int, tail: str) -> list[list[Clause]]:
        later = range(index + 1, min(len(self.texts), index + 1 + MAX_RESULT_SENTENCES))
        return [[Clause(part) for part in clauses(tail)], *(self.sentence(i) for i in later)]

    def recovered(self, index: int, match: re.Match[str], named: str | None) -> bool:
        """Whether failed work later passed or was cancelled. Being finished, or having results, is not a pass."""
        wanted = task_names(named or match["subject"])
        text = self.texts[index]
        tail = PASSED_ON_RERUN.sub(r"\g<verdict>", text[match.end() :])
        identified = FAILED_THEN_PASS.search(text, match.start())
        if identified and identified.start() < match.end():
            # The pass belongs to the same subject, so the whole clause decides it, with any "some" or "two of".
            start, end = clause_ending(text, match)
            whole = Clause(text[start:end])
            counted = PART_OF.search(text[start : match.start()] + match.group())
            if whole.passed and not counted and wanted <= whole.names:
                return True
            tail = text[end:]
        shortcut = THEN_PASSED.search(tail)
        if shortcut and not other_subject(shortcut.group(), wanted) and not predates(tail, shortcut.end() - 1):
            return True
        referable = True
        # The place of the failure is not the failed work, but a later "it" can mean the place.
        place = FAILURE_PLACE.match(tail)
        others = {place.group().endswith("s")} if place else set()
        for group in self.following(index, tail[place.end() :] if place else tail):
            for clause in group:
                names = {name for name in clause.names if name[0] not in REPAIRS}
                same = {
                    name for name in wanted
                    if name in names or any(noun == name[0] and qualifier in SAME_WORK for noun, qualifier in names)
                }
                if clause.separate or (names and not same):
                    referable = False
                    continue
                others = clause.others if names else others | clause.others
                if names:
                    referable = True
                    if clause.passed or clause.cancelled:
                        wanted = wanted - same
                elif referable:
                    pronoun = (clause.plural and True not in others) or (clause.singular and False not in others)
                    if (pronoun and (clause.passed or clause.cancelled)) or clause.rerun_passed or clause.all_passed:
                        return True
                if not wanted:
                    return True
        return False

    def all_returned(self, index: int, match: re.Match[str], wanted: set[tuple[str, str]], tail: str) -> bool:
        """Whether a bare "all passed" can only mean the delegated work, with no other work beside it."""
        text = self.texts[index]
        if not any(noun.endswith("s") or noun == "suite" for noun in work_names(text[match.start() : match.end()]).values()):
            return False
        before = [Clause(part) for part in clauses(text[: match.start()])]
        if index:
            before += self.sentence(index - 1)
        for clause in before:
            if any(has(CHECKS, noun) for noun, _ in clause.names - wanted) and not clause.verified:
                return False
        following = [clause for group in self.following(index, tail) for clause in group]
        for position, clause in enumerate(following):
            if clause.separate or clause.names - wanted or clause.others:
                return False
            if clause.own_action and not (clause.names or clause.results or clause.plural):
                return False
            if clause.all_passed and not clause.names:
                return not any(later.failed for later in following[position + 1 : position + 2])
        return False


def pronoun_checks(sentences: list[Sentence], index: int, match: re.Match[str]) -> str | None:
    """The clause naming the checks that "it" or "them" stands for, matched by number."""
    if match["pronoun"] is None:
        return None
    previous = sentences[index - 1].text if index else ""
    for source in (*reversed(clauses(sentences[index].text[: match.start()])), *reversed(clauses(previous))):
        nouns = re.findall(rf"\b{CHECKS}\b", source)
        if nouns:
            return source if nouns[-1].endswith("s") == (match["pronoun"] != "it") else None
    return None


def needs_owner_sign_in(texts: list[str], index: int, match: re.Match[str]) -> bool:
    """Whether a failure is put down to a step only the owner can take."""
    cause = CAUSE.search(texts[index], match.end())
    if cause:
        rest = FAILURE_EDGE.split(cause["rest"])[0]
        if asserted(SIGN_IN_NEED, rest) or names_owner_gate(re.sub(SIGN_IN, "", rest)):
            return True
    following = texts[index + 1] if index + 1 < len(texts) else ""
    return asserted(SIGN_IN_NEED, following) and not has(GATED, following)


def current_failure(texts: list[str], index: int, match: re.Match[str]) -> bool:
    """Whether a match reports a failure that is neither denied nor past."""
    text = texts[index]
    start, _ = clause_ending(text, match)
    before = re.split(r"\band\b", text[start : match.start()])[-1]
    denial = f"{CLAUSE_EDGE.split(before)[-1]}{text[match.start() : match.start('state')]}"
    if NEGATIVE.search(denial) or re.search(r"\b(?:0|zero)\b", denial) or re.search(r"\b(?:when|once)\b", before):
        return False
    after = text[match.end() :]
    # "That failed passed before this change" dates the pass, not the failure.
    dated = PASSED.split(FAILURE_EDGE.split(after)[0])[0]
    if not FAILURE_PAST.search(f"{before}{match.group()}{dated}"):
        return True
    following = texts[index + 1] if index + 1 < len(texts) else ""
    return any(asserted(STILL_FAILING, part) for part in (match.group(), after, following))


def contradicts_completion(sentences: list[Sentence], cancellations: Cancellations, outcomes: Outcomes) -> bool:
    """Whether named work was not done or failed, with no later result, cancellation or owner step to explain it."""
    texts = outcomes.texts
    status_only = any(STATUS_ONLY.search(text) for text in texts)
    for index, text in enumerate(texts):
        for pattern in (NOT_DONE, FAILED):
            for match in pattern.finditer(text):
                named = None
                if pattern is FAILED:
                    if status_only or not current_failure(texts, index, match) or needs_owner_sign_in(texts, index, match):
                        continue
                    named = pronoun_checks(sentences, index, match)
                work = named or match["subject"] or first_object(match["work"])
                if not has(WORK, work) or CONDITIONAL.search(text[: match.start()]):
                    continue
                if owner_only(work) and not has(CHECKS, work):
                    continue
                start, end = clause_ending(text, match)
                part, whole = (named, named) if named else (text[start:end], text)
                if not cancellations.covers(part, whole) and not outcomes.settled(index, match, named):
                    return True
    return False


def awaits_sign_in(texts: list[str], index: int, match: re.Match[str]) -> bool:
    """Whether the agent's own step is stated to follow the owner's sign-in."""
    text = texts[index]
    if OWN_NEED.search(match["work"]):
        return False
    if LEADING_SIGN_IN.search(text[: match.start()]):
        step = match["work"]
    else:
        wait = AFTER_SIGN_IN.search(match["work"])
        following = texts[index + 1] if index + 1 < len(texts) else ""
        if wait:
            step = match["work"][: wait.start()]
        elif THEN_SIGN_IN.search(following.rstrip(" .!;")):
            step = match["work"]
        else:
            return False
    # "Run the unit tests and run the integration tests once you sign in" delays only the second step.
    return not any(has(WORK, step[: joined.start()]) for joined in SECOND_STEP.finditer(step))


def leaves_checks_open(sentences: list[Sentence], cancellations: Cancellations, outcomes: Outcomes,
                       independent_done: bool) -> bool:
    """Whether the agent still owes work itself, or a worker has it and no verified result is reported."""
    for index, sentence in enumerate(sentences):
        text = sentence.text
        for pattern in (OWN_NEED, DELEGATED, WORKER_RUNNING):
            for match in pattern.finditer(text):
                named = None
                if pattern is OWN_NEED:
                    if sentence.guide or CONDITIONAL.search(text[: match.start()]):
                        continue
                    if not has(WORK, first_object(match["work"])):
                        named = pronoun_checks(sentences, index, match)
                        if named is None:
                            continue
                    if not routine_target(match["verb"], match["work"]):
                        continue
                    if independent_done and awaits_sign_in(outcomes.texts, index, match):
                        continue
                if NEGATIVE.search(CLAUSE_EDGE.split(text[: match.start()])[-1]):
                    continue
                start = match.start("subject" if pattern is not OWN_NEED and match["subject"] else "work")
                span = next(span for span in clause_spans(text) if start <= span[1])
                part, whole = (named, named) if named else (text[slice(*span)], text)
                if not cancellations.covers(part, whole) and not outcomes.settled(index, match, named):
                    return True
    return False


def returned_delegation(part: str, index: int, outcomes: Outcomes) -> bool:
    """Whether a clause calls work remaining only because it was delegated, and its result is now verified."""
    if asserted(ACTIVE, part):
        return False
    text = outcomes.texts[index]
    offset = text.find(part)
    match = DELEGATED.search(text, offset, offset + len(part)) if offset >= 0 else None
    return match is not None and outcomes.settled(index, match)


def counted_part(text: str) -> str | None:
    """The clause a progress count describes: its own, else the one before it, else the one after."""
    parts = clauses(text)
    for index, part in enumerate(parts):
        if not PROGRESS_COUNT.search(part) or SEPARATE.search(part):
            continue
        for candidate in (part, *parts[max(0, index - 1) : index], *parts[index + 1 : index + 2], text):
            if unfinished(candidate):
                if BUILD_COUNT.search(part) and not COUNTED_AS_BUILD.search(candidate):
                    return None
                return candidate if has(CHECKS, candidate) and not SEPARATE.search(candidate) else None
    return None


def defers_work(text: str, independent_done: bool) -> bool:
    match = DEFERRED.search(text)
    if match is None or negated(text, match.start()):
        return False
    subject = f"{text[: match.start()]} {text[match.end() :]}"
    if not DEFER_VERB.search(subject) or HISTORY.search(subject):
        return False
    if SEPARATE.search(subject) and has(WORK, subject) and not exhausted(text):
        return True
    if owner_only(subject):
        return (has(CHECKS, subject) or re.search(r"\b(?:docs?|documentation|readme)\b", subject) is not None) and not has(SIGN_IN, subject)
    if has(WORK, subject):
        return True
    return not independent_done


def holds_other_work(text: str) -> bool:
    """Whether a wait, or a stated next step, holds back work beyond the owner's own step."""
    waits = asserted(WAITING, text)
    if not waits and not FUTURE.search(text):
        return False
    pieces = ["", *WAIT_EDGE.split(text)]
    for edge, piece in zip(pieces[::2], pieces[1::2]):
        part = piece.strip(" .!?")
        wait = WAITING.search(part)
        if wait:
            answer = re.search(rf"\b{ANSWER}\b", part[wait.start() :])
            split = wait.start() + answer.start() if answer else wait.end()
            if has(WORK, PUBLISHABLE.sub("", part[:split])) or (has(WORK, part[split:]) and not owner_only(part[split:])):
                return True
            continue
        if edge == "because" or not has(WORK, part) or NEGATIVE.search(part) or GATED_LEAD.search(part):
            continue
        if any(pattern.search(part) for pattern in (COMPLETE, WORK_PASSED, DID_WORK, ONLY_STEP)):
            continue
        if owner_only(part) and not has(CHECKS, part) and not has(r"(?:docs?|documentation|readme)", part):
            continue
        held = edge in HOLDS_BACK or HELD_STATE.search(part) if waits else edge == "then" or FUTURE.search(part)
        if held or LEADING_STEP.search(part):
            return True
    return False


def work_names(text: str) -> dict[tuple[str, str], str]:
    """Each (noun, qualifier) pair in the text, with the noun as written."""
    names = {}
    for match in re.finditer(rf"\b{WORK}\b", text):
        preceding = re.search(r"\b([a-z]+)\s+$", text[: match.start()])
        modifier = preceding.group(1) if preceding else ""
        if modifier in {"the", "a", "an", "your", "my", "our", "this", "that", "other", "all"}:
            modifier = ""
        names[match.group().rstrip("s"), modifier] = match.group()
    return names


class Cancellations:
    def __init__(self, sentences: list[Sentence]) -> None:
        self.generic = False
        # A cancelled task was named with a noun outside the vocabulary.
        self.unrecognised = False
        self.names: set[tuple[str, str]] = set()
        # Nouns that a later unqualified mention can refer back to.
        self.referable: set[str] = set()
        rivals: set[tuple[str, str]] = set()
        for sentence in sentences:
            parts = clauses(sentence.text)
            for clause in parts:
                rivals.update(
                    (match["noun"].rstrip("s"), match["qualifier"]) for match in QUALIFIED_WORK.finditer(clause)
                )
                match = USER_CANCELLED.search(clause)
                if match is None or negated(clause, match.start()):
                    continue
                found = work_names(clause)
                if found or owner_only(clause):
                    self.generic |= any(name in {"work", "task"} and not modifier for name, modifier in found)
                elif len(parts) > 1 and CANCELLED_OBJECT.search(clause):
                    self.unrecognised = True
                else:
                    self.generic = True
                self.names.update(found)
                self.referable.update(found.values())
        distinct = {noun for noun, qualifier in rivals if (noun, qualifier) not in self.names}
        self.referable = {noun for noun in self.referable if noun.rstrip("s") not in distinct}

    def covers(self, part: str, sentence: str) -> bool:
        """Whether the clause concerns cancelled work. A clause naming no work takes its subject from the sentence."""
        text = part if work_names(part) else sentence
        if SEPARATE.search(QUALIFIED_RECIPIENT.sub(r"\g<lead>", text)):
            return False
        match = USER_CANCELLED.search(text)
        if match and not negated(text, match.start()) and re.search(
            r"\bso (?:i|we)\b|\bas (?:you )?(?:asked|requested)|at your|per your", text
        ):
            return True
        current = work_names(text)
        if self.generic:
            return True
        if self.unrecognised and asserted(STOPPED, part) and current.keys() <= {("work", ""), ("task", "")}:
            return True
        if not current:
            return bool(self.names) and re.search(r"\b(?:it|them|that)\b", text) is not None
        collective = re.search(r"\b(?:all|every|each|both)\b", text)
        return all(
            name in self.names or (not name[1] and not collective and noun in self.referable)
            for name, noun in current.items()
        )


def abandons_work(sentences: list[Sentence], index: int, any_unfinished: bool,
                  cancellations: Cancellations) -> bool:
    text = sentences[index].text
    if not asserted(STOPPED, text):
        return False
    parts = [part for part in clauses(text) if asserted(STOPPED, part)] or [text]
    if all(
        (HISTORY.search(part) and not re.search(r"\b(?:still|remains?|outstanding|until)\b", part))
        or cancellations.covers(part, text)
        for part in parts
    ):
        return False
    if any_unfinished:
        return True
    following = sentences[index + 1].text if index + 1 < len(sentences) else ""
    resumed = RESUMED.search(re.sub(r"\b(?:before|until|without)\b.*", "", text)) or RESUMED.search(following)
    if owner_only(text) or resumed:
        return False
    return STOPPED_WORK.search(text) is not None


def mark_guides(sentences: list[Sentence]) -> None:
    whole_reply = not any(DID_WORK.search(s.text) or unfinished(s.text) for s in sentences)
    if whole_reply and any(REQUESTED_GUIDE.search(s.text) or HOW_TO.search(s.text) for s in sentences):
        for sentence in sentences:
            sentence.guide = True
        return
    active = False
    for sentence in sentences:
        if asserted(REQUESTED_GUIDE, sentence.text):
            active = True
        elif not sentence.listed and not BARE_DIRECTIVE.search(sentence.text) and not sentence.text.startswith("cmd"):
            active = False
        sentence.guide = active


def hands_back(message: str) -> bool:
    sentences = split_sentences(message)
    texts = [s.text for s in sentences]
    mark_guides(sentences)

    complete = any(asserted(COMPLETE, t) for t in texts)
    independent_done = any(exhausted(t) or (NAMED_DECISION.search(t) and re.search(r"\bonly remaining dependency\b", t)) for t in texts)
    cancellations = Cancellations(sentences)
    outcomes = Outcomes(texts)
    open_parts = [
        [part for part in unfinished_parts(t) if not returned_delegation(part, index, outcomes)]
        for index, t in enumerate(texts)
    ]
    any_unfinished = any(open_parts)

    for index, sentence in enumerate(sentences):
        if not sentence.guide and directs_user(sentence, complete):
            return True
        if (
            asks_to_report(sentences, index)
            or seeks_routine_permission(sentences, index)
            or defers_work(sentence.text, independent_done and not any_unfinished)
            or abandons_work(sentences, index, any_unfinished, cancellations)
        ):
            return True

    waits = [t for t in texts if asserted(WAITING, t)]
    gates = [t for t in texts if names_owner_gate(t)]
    if not any(STATUS_ONLY.search(t) for t in texts):
        if past_work_still_live(texts, cancellations):
            return True
        if leaves_checks_open(sentences, cancellations, outcomes, independent_done):
            return True
        for text, parts in zip(texts, open_parts):
            counted = None if waits or gates else counted_part(text)
            if any(part != counted and not cancellations.covers(part, text) for part in parts):
                return True
    if any(SEPARATE.search(QUALIFIED_RECIPIENT.sub(r"\g<lead>", t)) and asserted(OUTSTANDING, t) and unfinished(t) for t in texts):
        if not any(STATUS_ONLY.search(t) for t in texts):
            return True
    if waits:
        named = any(owner_only(t) for t in waits + gates) or any(OWNER_ONLY.search(t) for t in texts)
        named = named or (independent_done and any(owner_only(t) for t in texts) and any(GATE_REQUEST.search(t) for t in waits))
        named = named or (independent_done and any(re.search(r"\bonly remaining (?:step|action) needs? (?:your|the owner's) approval\b", t) for t in waits))
        named = named or (independent_done and any(NAMED_DECISION.search(t) and re.search(
            r"\bonly remaining dependency\b", t) for t in texts))
        named = named or (independent_done and any(NAMED_DECISION.search(t) for t in waits))
        passed = any(asserted(WORK_PASSED, t) for t in texts)
        if passed and not independent_done and contradicts_completion(sentences, cancellations, outcomes):
            return True
        passed = passed and not any(holds_other_work(t) for t in texts)
        return not (named and (independent_done or complete or passed))
    return False


def should_block(raw: bytes) -> bool:
    if len(raw) > MAX_INPUT_BYTES:
        return False
    try:
        event = json.loads(raw.decode("utf-8-sig"))
    except (ValueError, RecursionError):
        return False
    if not isinstance(event, dict) or event.get("hook_event_name") != "Stop":
        return False
    if event.get("stop_hook_active") is not False:
        return False
    message = event.get("last_assistant_message")
    return isinstance(message, str) and bool(message.strip()) and hands_back(message)


def main() -> int:
    raw = sys.stdin.buffer.read(MAX_INPUT_BYTES + 1)
    if len(raw) > MAX_INPUT_BYTES:
        # Drain the pipe so an oversized event does not break the sending client.
        while sys.stdin.buffer.read(65536):
            pass
    print(json.dumps({"decision": "block", "reason": REASON} if should_block(raw) else {}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
