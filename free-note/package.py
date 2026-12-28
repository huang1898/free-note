"""Make a clean x64 archive, optionally with the verified local plugin set."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
EDITOR = ROOT / 'PowerEditor'
INSTALLER = EDITOR / 'installer'


def editor_files():
    yield EDITOR / 'bin64/free-note.exe', 'free-note.exe'
    yield ROOT / 'LICENSE', 'LICENSE'
    yield ROOT / '使用说明.md', '使用说明.md'
    yield HERE / 'defaults/config.xml', 'config.xml'
    yield INSTALLER / 'nativeLang/chineseSimplified.xml', 'nativeLang.xml'
    for name in ('langs.model.xml', 'stylers.model.xml', 'tabContextMenu_example.xml',
                 'toolbarButtonsConf_example.xml'):
        yield EDITOR / 'src' / name, name
    for src, dest in [(INSTALLER / 'APIs', 'autoCompletion'),
                      (INSTALLER / 'nativeLang', 'localization'),
                      (INSTALLER / 'functionList', 'functionList'),
                      (INSTALLER / 'themes', 'themes'),
                      (EDITOR / 'bin/userDefineLangs', 'userDefineLangs')]:
        for file in sorted(src.glob('*.xml')):
            yield file, f'{dest}/{file.name}'
    yield ROOT / 'scintilla/License.txt', 'licenses/Scintilla.txt'
    yield ROOT / 'lexilla/License.txt', 'licenses/Lexilla.txt'
    yield ROOT / 'scintilla/test/unit/LICENSE_1_0.txt', 'licenses/Boost.txt'
    yield EDITOR / 'src/pugixml/LICENSE.md', 'licenses/pugixml.md'
    yield HERE / 'editor-notices.txt', 'licenses/editor-notices.txt'


def package(components, unpack):
    if unpack and unpack.exists():
        raise FileExistsError(f'Choose a new folder to preserve the existing session: {unpack}')
    suffix = '' if components else '-core'
    archive = ROOT / f'free-note-Windows-x64{suffix}.zip'
    temporary = archive.with_suffix('.zip.tmp')
    with ZipFile(temporary, 'w', compression=ZIP_DEFLATED) as z:
        for file, name in editor_files():
            z.write(file, 'free-note/' + name)
        for marker in ('doLocalConf.xml', 'disableNppAutoUpdate.xml'):
            z.writestr('free-note/' + marker, '<!-- free-note portable -->\n')
        if components:
            for notice in sorted((HERE / 'notices').iterdir()):
                if notice.is_file():
                    z.write(notice, 'free-note/licenses/' + notice.name)
            # The binary manifest excludes user settings, backup files and custom scripts.
            for entry in (HERE / 'components.sha256').read_text(encoding='utf-8').splitlines():
                digest, path = entry.split('  ', 1)
                data = (components / path).read_bytes()
                if sha256(data).hexdigest() != digest:
                    raise ValueError(f'Unexpected component version: {path}')
                z.writestr('free-note/' + path, data)
            z.write(HERE / 'defaults/gup.xml', 'free-note/updater/gup.xml')
    temporary.replace(archive)
    print(archive)
    if unpack:
        with ZipFile(archive) as z:
            for name in z.namelist():
                output = unpack / name.removeprefix('free-note/')
                output.parent.mkdir(parents=True, exist_ok=True)
                output.write_bytes(z.read(name))
        print(unpack.resolve() / 'free-note.exe')


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--components', type=Path, help='Directory with the matching x64 plugins and WinGUp')
    parser.add_argument('--unpack', type=Path, help='Also extract to a new directory')
    args = parser.parse_args()
    package(args.components, args.unpack)
