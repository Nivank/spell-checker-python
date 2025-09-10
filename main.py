import tkinter as tk
from tkinter import messagebox
from spellchecker import SpellChecker

class SpellingCheckerApp:
    def __init__(self, master):
        self.master = master
        master.title("Spelling Checker")
        self.label = tk.Label(master, text="SMART SPELL:")
        self.label.pack()
        self.text_entry = tk.Text(master, height=5, width=50, font=("Arial", 12))
        self.text_entry.pack()
        self.text_entry.bind("<KeyRelease>", self.predict_words)
        self.suggestions_listbox = tk.Listbox(master, height=5)
        self.suggestions_listbox.pack()
        self.suggestions_listbox.bind("<Double-Button-1>", self.correct_spelling)
        self.check_button = tk.Button(master, text="Check Spelling", command=self.check_spelling)
        self.check_button.pack()
        self.text_entry.tag_configure("misspelled", foreground="red")

    def predict_words(self, event):
        current_text = self.text_entry.get("1.0", tk.END)
        words = current_text.split()
        if words:
            last_word = words[-1]
            if last_word:
                spell = SpellChecker()
                suggestions = list(spell.candidates(last_word))
                self.suggestions_listbox.delete(0, tk.END)
                for suggestion in suggestions:
                    self.suggestions_listbox.insert(tk.END, suggestion)

    def check_spelling(self):
        text = self.text_entry.get("1.0", tk.END)
        self.text_entry.tag_remove("misspelled", "1.0", tk.END)
        spell = SpellChecker()
        misspelled = spell.unknown(text.split())
        if misspelled:
            corrected_text = {}
            for word in misspelled:
                suggestions = spell.candidates(word)
                corrected_text[word] = suggestions
                start_index = "1.0"
                while True:
                    start_index = self.text_entry.search(word, start_index, stopindex=tk.END)
                    if not start_index:
                        break
                    end_index = f"{start_index}+{len(word)}c"
                    self.text_entry.tag_add("misspelled", start_index, end_index)
                    start_index = end_index
            message = "Misspelled words and suggestions:\n"
            for word, suggestions in corrected_text.items():
                message += f"{word}: {', '.join(suggestions)}\n"
            messagebox.showinfo("Spelling Checker", message, width=400, height=3000)
        else:
            messagebox.showinfo("Spelling Checker", "No misspelled words found.")

    def correct_spelling(self, event):
        selection = self.suggestions_listbox.curselection()
        if selection:
            selected_suggestion = self.suggestions_listbox.get(selection[0])
            current_text = self.text_entry.get("1.0", tk.END)
            words = current_text.split()
            if words:
                words[-1] = selected_suggestion
            updated_text = " ".join(words)
            self.text_entry.delete("1.0", tk.END)
            self.text_entry.insert("1.0", updated_text)
            self.text_entry.tag_remove("misspelled", "1.0", tk.END)

def main():
    root = tk.Tk()
    app = SpellingCheckerApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
