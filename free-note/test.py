"""Validate the portable archive, then exercise the real editor's parser CLI."""
import json
from pathlib import Path
import shutil
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / 'PowerEditor/Test/FunctionList'
FIXTURES = ROOT / 'PowerEditor/installer/filesForTesting'


def check_archive(path, work):
    with ZipFile(path) as archive:
        names = archive.namelist()
        assert len(names) == len(set(names)) and archive.testzip() is None
        assert all(n.startswith('free-note/') and '..' not in Path(n).parts for n in names)
        assert not any(Path(n).name.lower() in {
            'notepad++.exe', 'shortcuts.xml', 'session.xml', 'cloud', 'config.ini'
        } or '/backup/' in n.lower() for n in names)
        archive.extractall(work)
    app = work / 'free-note'
    exe = app / 'free-note.exe'
    binary = exe.read_bytes()
    pe = struct.unpack_from('<I', binary, 60)[0]
    assert binary[pe:pe+6] == b'PE\x00\x00\x64\x86'
    assert 'free-note.Instance'.encode('utf-16-le') in binary
    assert 'nppInstance'.encode('utf-16-le') not in binary
    assert (app / 'doLocalConf.xml').exists() and (app / 'disableNppAutoUpdate.xml').exists()
    gui = ET.parse(app / 'config.xml').getroot()
    assert {node.tag for node in gui} == {'GUIConfigs'}
    assert gui.find(".//GUIConfig[@name='ToolBar']").text == 'standard'
    assert gui.find(".//GUIConfig[@name='ScintillaPrimaryView']").get('zoom') == '2'
    assert gui.find(".//GUIConfig[@name='DarkMode']").get('enable') == 'no'
    assert gui.find(".//GUIConfig[@name='noUpdate']").get('autoUpdateMode') == '0'
    assert (app / 'nativeLang.xml').read_bytes() == (app / 'localization/chineseSimplified.xml').read_bytes()
    assert ET.parse(app / 'nativeLang.xml').find(".//Item[@id='47000']").get('name') == '关于 free-note'
    for folder in ('localization', 'functionList', 'themes', 'autoCompletion', 'userDefineLangs'):
        print(folder, len(list((app / folder).glob('*.xml'))), flush=True)
    if not path.name.endswith('-core.zip'):
        assert (app / 'updater/GUP.exe').is_file()
        assert (app / 'plugins/Config/nppPluginList.dll').is_file()
        for plugin in ('JsonTools', 'mimeTools', 'NppConverter', 'NppExport', 'NPPJSONViewer'):
            assert (app / 'plugins' / plugin / (plugin + '.dll')).is_file()
    print(f'Archive OK: {len(names)} files', flush=True)
    return exe


def result(path):
    return json.loads(path.read_text(encoding='utf-8-sig').replace(r'\r\n', r'\n'))


def test_parsers(exe, work):
    # Use the same two UDL overrides as the upstream localUnitestLauncher.
    for name in ('overrideMap.xml', 'regexGlobalTest.xml'):
        shutil.copyfile(FIXTURES / name, exe.parent / 'functionList' / name)
    tests = sorted(CASES.rglob('unitTest'))
    assert tests
    for fixture in tests:
        name = fixture.relative_to(CASES)
        language = name.parts[0]
        flag = '-udl=' + language[4:] if language.startswith('udl-') else '-l' + language
        sample = work / '中文 path' / name
        sample.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(fixture, sample)
        subprocess.run([str(exe), '-noPlugin', '-nosession', '-export=functionList',
                        flag, str(sample)], check=True, timeout=40)
        actual = result(sample.with_suffix('.result.json'))
        expected = result(fixture.with_suffix('.expected.result'))
        assert actual == expected, f'{name}: {actual!r} != {expected!r}'
        print(f'OK {name.parent}', flush=True)
    print(f'{len(tests)} function list tests passed', flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run these tests without python -O')
    archive = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'free-note-Windows-x64.zip'
    with TemporaryDirectory(prefix='free-note-test-') as folder:
        work = Path(folder)
        executable = check_archive(archive, work)
        test_parsers(executable, work)
