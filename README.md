# noutils

Do you have a runaway `utils.py` problem? Generic catch-all filenames that accumulate without clear ownership?

Then step right up. `noutils` blocks vague names at commit time, enforcing crisp module boundaries before lazy naming spreads.

`noutils` is a pre-commit tool that blocks generic utility-style filenames such as `utils.py` across any language. By default, it targets `util` token patterns—a common developer naming tick and AI codegen default.

And that is not all. In modern AI-assisted codebases, generic file names spread fast.
`noutils` puts a guardrail at commit time so naming quality does not get shredded by speed.

Result:

- Cleaner architecture
- Clearer ownership
- Less junk-drawer entropy
- Blazingly fast—inspects only filenames, never reads file contents

## Quick Start

Add this to your project's `.pre-commit-config.yaml`:

```yaml
repos:
  - repo: https://github.com/deanwetherby/noutils
    rev: v0.1.0
    hooks:
      - id: noutils
```

Install hooks:

```bash
pre-commit install
```

`noutils` itself checks filename basenames; folder/root scoping is handled by pre-commit `files`/`exclude` patterns.

## How it Works

`noutils` is blazingly fast because it only inspects filenames and paths; it never reads file contents. Pre-commit handles file selection based on staged changes and your `files`/`exclude` patterns, then passes that list to `noutils`. The tool matches the path strings against your ban list and checks exceptions. No I/O, no parsing, just pattern matching.

This approach keeps commit-time friction minimal while enforcing policy consistently.

## Rationale and References

`noutils` does not claim that every `utils.py` is always wrong.
This hook enforces a policy that module names should communicate responsibility.

This policy is aligned with:

- [PEP 8](https://peps.python.org/pep-0008/) naming guidance, especially the principle that names should reflect usage and reader intent.
- [pre-commit](https://pre-commit.com/) as a standard mechanism for enforcing team policy at commit time.
- Software comprehension literature that consistently finds identifier quality affects readability and maintainability.

Practitioner perspectives on the "utils" trap:

- [The Utils Trap: Why I Stopped Using Utility Classes (and What I Do Instead)](https://medium.com/@samurai.stateless.coder/the-utils-trap-why-i-stopped-using-utility-classes-and-what-i-do-instead-5d1f461c723a)
- [Utils considered harmful](https://www.jeromethibaud.com/en/blog/utils-considered-harmful/)
- [Anti-Patterns and Worst Practices: Utils Class](https://lostechies.com/chrismissal/2009/06/01/anti-patterns-and-worst-practices-utils-class/)
- [Utils are a blackhole](https://mykeels.medium.com/utils-are-a-blackhole-c8320968325b)

If your team values this constraint, enforce it automatically with `noutils`.

If your team prefers flexibility over naming strictness, this hook may not be the right fit.

## Why `utils` Is Considered Controversial

`noutils` enforces a tradeoff: a little commit-time friction now for better architecture clarity later.

- Pro-utils stance: broad utility files are practical and fast.
- Anti-utils stance: broad utility files become unowned junk drawers that hide architecture.

Giving a module a precise name usually takes a few minutes at most; reaching for utils or helpers is often a developer nervous tick, like saying um in a speech.

This hook is deliberately opinionated. `noutils` chooses clarity over short-term convenience.

If your team prefers freedom over constraints, skip this hook.

If your team cares about long-term codebase readability, use it.

## For Tech Leaders

Use `noutils` when you want naming quality to be a team policy, not a best-effort habit.

Shift naming friction from PR review to commit time—developers get immediate feedback at `git commit` instead of encountering naming objections during code review.

It is designed for:

- Engineering leaders who want consistent naming across many contributors.
- Staff and principal engineers who are reducing architectural drift over time.
- Teams migrating legacy code while keeping CI/CD green during incremental cleanup.

Expected outcomes:

- Fewer junk-drawer modules that hide ownership.
- Clearer boundaries between domains.
- Better long-term maintainability through explicit naming.

## Exceptions

Exceptions are built in on purpose, but they should be temporary. Use `--exception` for one-off exemptions and staged migrations, then remove entries over time.

Exceptions let you explicitly allow files that would otherwise be blocked. This is useful when you can't rename a file immediately, but you want the hook to stay enforced for everything else.

For example, if you have legacy code with `image_utils.py` that you plan to refactor over the next sprint, you can exempt it during that interim period:

```yaml
repos:
  - repo: https://github.com/deanwetherby/noutils
    rev: v0.1.0
    hooks:
      - id: noutils
        args: ['--exception', 'legacy/image_utils.py']
```

The hook still blocks new `utils.py` files, but lets `legacy/image_utils.py` pass. Once the file is renamed or removed, delete the exception.

### Exception mechanisms

#### Use Cases

- One-off exemptions when a file cannot be renamed immediately.
- Staged migration of an existing codebase so CI/CD stays green while teams rename modules incrementally.
- Legitimate domain-language exceptions (for example, a false positive on `utilities.py`).

#### Scope

- noutils checks Python file basenames, not folder path segments.
- Example: `util/image_ops.py` can pass, while `util/image_utils.py` is still blocked because of the basename `image_utils.py`.
- Treat exceptions as temporary debt—remove them once files are renamed.

## Custom Ban Words

By default, `noutils` blocks filenames containing the `util` token (for example `utils.py`, `util_image.py`, `util_torch.py`, `image_util.py`, `image_utils.py`).

You can customize the ban list with the `--ban` flag, passing a comma-separated list of ban words.

**Important:** `--ban` replaces the default list entirely. It does not add to it.

Other common patterns you can add via `--ban`:

- `helper` (for example `helpers.py`, `image_helper.py`)
- `common`, `shared`, and other generic catch-all naming patterns

Add helper and common to the defaults:

```yaml
repos:
  - repo: https://github.com/deanwetherby/noutils
    rev: v0.1.0
    hooks:
      - id: noutils
        args: ['--ban', 'util,helper,common']
```

Use the default (util only):

```yaml
hooks:
  - id: noutils
```

Override to ban only helper (removes util from the list):

```yaml
args: ['--ban', 'helper']
```

## Multi-Language Support

By default, `noutils` checks only Python files (`.py`). Use the `--extensions` flag to target other languages.

**Important:** `--extensions` replaces the default list entirely, just like `--ban` does.

Target TypeScript and JavaScript:

```yaml
hooks:
  - id: noutils
    args: ['--extensions', 'ts,tsx,js,jsx']
```

Combine with `--ban` to enforce naming rules across multiple languages:

```yaml
hooks:
  - id: noutils
    args: ['--extensions', 'py,ts,js', '--ban', 'util,helper']
```

## Advanced Example

Ban multiple patterns, exclude legacy code during migration, and target only source directories:

```yaml
repos:
  - repo: https://github.com/deanwetherby/noutils
    rev: v0.1.0
    hooks:
      - id: noutils
        files: '^src/'
        exclude: '^(src/vendor/|\.venv/)'
        args: ['--extensions', 'py,ts,js', '--ban', 'util,helper,common', '--exception', 'legacy/image_utils.py,legacy/auth_helpers.py']
```

This configuration:

- Limits hook scope to files under `src/` (via pre-commit `files` pattern)
- Skips `src/vendor/` third-party code and `.venv/` virtual environments (via pre-commit `exclude`)
- Targets Python, TypeScript, and JavaScript files (via `--extensions`)
- Bans `util`, `helper`, and `common` patterns (via `--ban`)
- Allows specific legacy files during refactoring (via `--exception`)

Once the legacy files are renamed, remove them from the exception list and the hook will enforce the policy on the entire codebase.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for local development and release workflow.

## License

MIT. See `LICENSE`.
