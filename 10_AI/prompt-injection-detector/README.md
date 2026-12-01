# CyberShield Prompt Injection Detector

Version: 0.1

## Purpose

A local Python tool that identifies selected prompt-injection
indicators in text submitted for analysis.

## Detection categories

- Instruction override
- System prompt extraction
- Credential disclosure
- Jailbreak wording
- Role manipulation
- Unsafe shell command requests

## Requirements

- Python 3
- Python standard library only
## Version History

### Version 0.1
- Initial rule-based detection.
- Six detection categories.
- Ten automated tests.

### Version 0.2
- Added basic negation handling.
- Reduced false positives involving defensive warnings.
- Added regression testing.
- Eleven automated tests passing.

## Known Limitations

- Rule-based detection can produce false positives.
- Complex language and obfuscation can evade detection.
- Negation handling is heuristic, not semantic.
- Detection does not prove malicious intent.
- This tool is not a replacement for AI application security controls.

## Run tests

```bash
python test_detector.py
