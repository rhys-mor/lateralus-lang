def test_valid_program():
    program = parse_program("fn main() { print(1) }")
    analyze_program(program)

def test_undefined_identifier():
    program = parse_program("fn main() { print(lower(1)) }")
    with pytest.raises(SemanticError) as exc_info:
        analyze_program(program)
    assert "Undefined identifier: lower" in str(exc_info.value)
    assert "did you mean 'str_lower'?" in str(exc_info.value)