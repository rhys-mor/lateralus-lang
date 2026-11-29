class SemanticError(Exception):
    def __init__(self, message, location, suggestions=None):
        self.message = message
        self.location = location
        self.suggestions = suggestions or []