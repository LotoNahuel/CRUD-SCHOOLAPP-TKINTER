def clear_form(self):
    for entry in self.entries.values:
        entry.delete(0, "end")