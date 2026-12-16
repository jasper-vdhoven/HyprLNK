# HyprLNK

A simple parser (and future analyser) for Microsoft Window's LNK file format utilising Fox-IT's
[disect.cstruct](https://github.com/fox-it/dissect.cstruct).

This parser will be the backend processing framework for a future Assemblyline service to aid in giving better
verdicts on LNK files.

# Usage

```shell
python3 hyprlnk.py -i ~/Samples/Windows/LNK/malware.lnk
```

# Tests

[pytest](https://docs.pytest.org/en/stable/) is used for unit testing. Refer to the pytest documentation to get started.

To run the test suite, run `pytest` from the virtual environment like so:

```shell
(hyprlnk) ❯ pytest
========================== test session starts ===========================
platform linux -- Python 3.13.9, pytest-9.1.1, pluggy-1.6.0
rootdir: /home/adev/Projects/hyprlnk
configfile: pyproject.toml
collected 20 items

tests/test_extra_data.py ..                                        [ 10%]
tests/test_lnk.py ......                                           [ 40%]
tests/test_oleps.py .........                                      [ 85%]
tests/test_utils.py ...                                            [100%]

=========================== 20 passed in 0.04s ===========================
```

# Sources & inspiration

- [MS-SHLLNK](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-shllink/16cb4ca1-9339-4d0c-a68d-bf1d6cc0f943)
- [MS-PROPSTORE](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-propstore/39ea873f-7af5-44dd-92f9-bc1f293852cc)
- [MS-OLEPS](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-oleps/bf7aeae8-c47a-4939-9f45-700158dac3bc)
- [MS-OAUT](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-oaut/bbb05720-f724-45c7-8d17-f83c3d1a3961)
- [LNK Shell Item](https://port139.hatenablog.com/entry/2018/03/24/121841)
- [Windows Shell Item format](https://github.com/libyal/libfwsi/blob/main/documentation/Windows%20Shell%20Item%20format.asciidoc)
- [Shell folder GUIDs](https://winshl-kb.readthedocs.io/en/latest/sources/shell-folders/index.html)
- [dissec.cstruct](https://docs.dissect.tools/en/stable/projects/dissect.cstruct/)
