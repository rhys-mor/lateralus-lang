def analyze_function(function):
    env = Environment()
    env.add_builtins(preamble_builtins)
    env.add_imports(function.imports)
    env.add_stdlib(function.stdlib)
    
    # Collect free identifiers in function body
    free_vars = set()
    for stmt in function.body:
        analyze_statement(stmt, env)
        free_vars.update(collect_free_vars(stmt))
    
    # Check for unresolved free identifiers
    for var in free_vars:
        if var not in env:
            raise SemanticError(
                f"Undefined identifier: {var}",
                function.source_location,
                suggestions=find_similar_names(var, env)
            )