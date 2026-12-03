import os

from cparser.generator import CodeGenerator


def test_generator(parser, update):
    code = _read_code_file()

    ast = parser.parse(code)

    generator = CodeGenerator(ast)
    gen_code = generator.generate()

    _write_compare_file("test_generator.c", gen_code, update)


def test_generator_debug_unmapped(parser, update):
    code = _read_code_file()

    ast = parser.parse(code)

    generator = CodeGenerator(
        ast,
        emit_line_directives=True,
        original_source_code=code,
        line_file_prefix="code_file.c"
    )
    gen_code = generator.generate()

    _write_compare_file("test_generator_debug_unmapped.c", gen_code, update)


def test_generator_debug_mapped(parser, update):
    code = _read_code_file()

    ast = parser.parse(code)
    ast_part = ast.children[0].children[1].children[0]

    generator = CodeGenerator(
        ast_part,
        emit_line_directives=True,
        original_source_code=code,
        line_file_prefix="code_single_func",
        line_adjust=10
    )
    gen_code = generator.generate()

    _write_compare_file("test_generator_debug_mapped.c", gen_code, update)


def _read_code_file():
    file_path = os.path.join(
        os.path.realpath(os.path.dirname(__file__)),
        "code.c"
    )

    with open(file_path, "r") as code_file:
        return code_file.read()


def _write_compare_file(name, code, update):
    file_path = os.path.join(
        os.path.realpath(os.path.dirname(__file__)),
        name
    )

    if update:
        with open(file_path, "w") as f:
            f.write(code)
    else:
        with open(file_path, "r") as f:
            assert code == f.read()
