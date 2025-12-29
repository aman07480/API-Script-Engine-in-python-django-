# script_engine.py
def execute_script(code, context):
    safe_globals = {
        "__builtins__": {},
    }
    safe_locals = context.copy()

    exec(code, safe_globals, safe_locals)
    return safe_locals.get("response", {})
