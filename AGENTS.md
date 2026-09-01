# Koine-OS - project context

## Context authority

This file owns runtime-neutral project context. Provider-specific files import it and contain mechanics only.

Start with `README.md` and `method/00-overview.md`. Use the nearest `INDEX.md` to find the file that owns a method, prompt, reviewer, template, or adapter.

## Project boundary

Koine-OS is a public, copy-and-own pack for systematic human-agent work. It contains methods, prompts, reviewers, templates, runtime adapters, and a fictional worked example.

This is a method pack, with no hosted service or required runtime. Teams adapt a copy inside their own repository.

## Change rules

- Keep runtime-neutral method outside provider adapter directories.
- Pair generators with explicit review criteria and measurable completion conditions.
- Keep INDEX files aligned with the contents they route.
- Preserve archive provenance and single ownership for durable facts.
- Keep the Perivale worked example fictional, public-safe, and internally coherent.
- Keep provider-specific setup inside the matching directory under `adapters/`.
- Review public changes under the contribution and licence rules in this repository.

## Publication relationship

This repository is the reviewed public method source. Private experimentation and build records do not belong here.
