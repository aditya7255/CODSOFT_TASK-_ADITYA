"""Interactive Phishing Awareness Training

Run with:
    python untitled.py

A self-contained Tkinter presentation with lessons, real-world cases,
practical defenses, and scored quizzes.
"""

import tkinter as tk
from tkinter import ttk, messagebox


SLIDES = [
    {
        "title": "Phishing Awareness Training",
        "subtitle": "Spot the trap. Verify the request. Protect your accounts.",
        "kind": "title",
    },
    {
        "title": "What Is Phishing?",
        "bullets": [
            "A social-engineering attack that tricks people into revealing secrets, opening malware, or sending money.",
            "Messages often imitate a trusted company, manager, bank, or contact.",
            "The goal may be passwords, MFA codes, payment details, or access to a device.",
            "Phishing can arrive by email, SMS, phone, social media, or messaging apps.",
        ],
    },
    {
        "title": "Spot a Suspicious Email",
        "bullets": [
            "Urgency or threats: ‘Your account closes today’ or ‘Act now.’",
            "Unexpected attachments, links, invoices, or password-reset requests.",
            "Sender address differs subtly from the real domain (paypa1.com, not paypal.com).",
            "Greeting is generic, grammar is poor, or the request is unusually personal.",
            "The link text says one destination but the actual URL points elsewhere.",
        ],
        "tip": "Hover over links without clicking. On a phone, press and hold to preview a link.",
    },
    {
        "title": "Fake Login Pages",
        "bullets": [
            "A fake page may copy a real brand’s logo and colors, but its URL is wrong.",
            "Look for misspellings, odd subdomains, extra words, or a non-HTTPS address.",
            "Never enter credentials after clicking a link in an unexpected message.",
            "Type the known company address yourself or use a saved bookmark.",
            "If a login page asks for an MFA code, password, and payment details, stop.",
        ],
        "tip": "A padlock means the connection is encrypted—not that the site is legitimate.",
    },
    {
        "title": "Fraudulent Websites",
        "bullets": [
            "Check the full domain: secure-login.example.com is different from example.com.secure-login.net.",
            "Be cautious of newly created domains, unusual extensions, and spelling errors.",
            "Search for the organization independently; do not use links from the message.",
            "Check contact details, privacy terms, reviews, and a verifiable physical address.",
            "Do not download software or allow remote access from an unverified website.",
        ],
        "tip": "Use a reputable URL checker or browser protections, but verify independently too.",
    },
    {
        "title": "Common Social Engineering",
        "bullets": [
            "Authority: ‘This is from the CEO/IT/security department.’",
            "Urgency: pressure to act before there is time to verify.",
            "Fear: warnings that accounts will be deleted or legal action will occur.",
            "Curiosity: an intriguing attachment, package notice, or leaked document.",
            "Trust and familiarity: impersonating a colleague, friend, or supplier.",
            "Reciprocity: offering a gift, refund, or favor before asking for information.",
        ],
    },
    {
        "title": "Case Study: The Urgent Invoice",
        "case": {
            "scenario": "A finance employee receives an email from a supplier with a new bank account and an urgent invoice.",
            "clues": [
                "The reply address differs from the supplier’s normal domain.",
                "The request is urgent and bypasses normal approval.",
                "The invoice has a login link instead of a normal document attachment.",
            ],
            "response": "Call the supplier using a known phone number. Confirm the bank details through a second channel. Do not reply to the suspicious email.",
        },
    },
    {
        "title": "Case Study: The ‘IT Support’ Call",
        "case": {
            "scenario": "A caller claims to be IT support and asks the employee to install a remote-control tool and share a one-time code.",
            "clues": [
                "The call is unexpected and asks for remote access.",
                "The caller pressures the employee to act immediately.",
                "The one-time code is a security factor—not something to share.",
            ],
            "response": "Hang up. Call the organization’s published IT number. Never share MFA codes or install tools from an unexpected caller.",
        },
    },
    {
        "title": "Practical Security Tips",
        "bullets": [
            "Pause before clicking, downloading, paying, or sharing information.",
            "Verify requests through a separate, trusted channel—call a known number or use a saved app.",
            "Use unique passwords and a password manager; enable MFA on important accounts.",
            "Keep devices and browsers updated, and use reputable security software.",
            "Report suspicious messages to your organization’s security team or email provider.",
            "If compromised: disconnect, change passwords from a clean device, revoke sessions, and report it immediately.",
        ],
    },
    {
        "title": "Quick Knowledge Check",
        "kind": "quiz",
    },
    {
        "title": "What Would You Do?",
        "kind": "scenario",
    },
    {
        "title": "Your Phishing Defense Plan",
        "bullets": [
            "STOP: Do not click, open, reply, pay, or share a code.",
            "CHECK: Inspect the sender, URL, request, and context.",
            "VERIFY: Use a trusted, separate channel—not the contact in the message.",
            "REPORT: Notify the appropriate security or abuse team.",
            "RECOVER: If you acted, change passwords, revoke sessions, and seek help promptly.",
        ],
        "tip": "When in doubt, verify. Legitimate organizations will understand a safety check.",
    },
]


QUIZZES = [
    {
        "question": "An email says your account will close in 30 minutes. What is the safest response?",
        "options": [
            "Click the link immediately to prevent closure",
            "Open the attachment to see the details",
            "Pause and verify through the official website or known contact",
            "Forward it to coworkers to ask what they think",
        ],
        "answer": 2,
        "feedback": "Correct: urgency is a warning sign. Verify through an independent, trusted channel.",
    },
    {
        "question": "Which URL is most likely to be a legitimate login page for ‘example.com’?",
        "options": [
            "https://example.com.login-secure.net",
            "https://login.example.com",
            "https://example-com.evil.test",
            "https://example.com@evil.test",
        ],
        "answer": 1,
        "feedback": "Correct: login.example.com is a subdomain of example.com. The other URLs have a different real domain.",
    },
    {
        "question": "A caller asks for your MFA code. What should you do?",
        "options": [
            "Read it aloud if the caller sounds official",
            "Never share it; end the call and contact the organization using a known number",
            "Share it only if the caller gives their employee ID",
            "Text it to the caller for verification",
        ],
        "answer": 1,
        "feedback": "Correct: MFA codes are secret. A legitimate support agent should not ask for them.",
    },
]


class PhishingTraining(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Phishing Awareness Training")
        self.geometry("980x680")
        self.minsize(820, 560)
        self.configure(bg="#081b33")

        self.slide_index = 0
        self.quiz_index = 0
        self.score = 0
        self.quiz_answered = False
        self.scenario_choice = None

        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("Nav.TButton", font=("Arial", 11), padding=8)

        self.main = tk.Frame(self, bg="#081b33")
        self.main.pack(fill="both", expand=True, padx=35, pady=25)

        self.header = tk.Label(
            self.main, text="", fg="#71d5ff", bg="#081b33",
            font=("Arial", 13, "bold")
        )
        self.header.pack(anchor="w")

        self.content = tk.Frame(self.main, bg="#081b33")
        self.content.pack(fill="both", expand=True, pady=18)

        self.nav = tk.Frame(self.main, bg="#081b33")
        self.nav.pack(fill="x")
        self.prev_btn = ttk.Button(self.nav, text="◀ Previous", style="Nav.TButton", command=self.previous)
        self.prev_btn.pack(side="left")
        self.progress = tk.Label(self.nav, text="", fg="#b7c8da", bg="#081b33", font=("Arial", 11))
        self.progress.pack(side="left", expand=True)
        self.next_btn = ttk.Button(self.nav, text="Next ▶", style="Nav.TButton", command=self.next)
        self.next_btn.pack(side="right")

        self.bind("<Right>", lambda _e: self.next())
        self.bind("<Left>", lambda _e: self.previous())
        self.bind("<Escape>", lambda _e: self.destroy())
        self.render()

    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def render(self):
        self.clear_content()
        slide = SLIDES[self.slide_index]
        self.header.config(text=f"MODULE  •  {self.slide_index + 1}/{len(SLIDES)}")
        self.progress.config(text=f"Slide {self.slide_index + 1} of {len(SLIDES)}")
        self.prev_btn.config(state="normal" if self.slide_index > 0 else "disabled")
        self.next_btn.config(text="Finish" if self.slide_index == len(SLIDES) - 1 else "Next ▶")

        if slide["kind"] == "title":
            self.render_title(slide)
        elif slide["kind"] == "quiz":
            self.render_quiz()
        elif slide["kind"] == "scenario":
            self.render_scenario()
        elif "case" in slide:
            self.render_case(slide)
        else:
            self.render_bullets(slide)

    def add_title(self, text):
        tk.Label(
            self.content, text=text, fg="#ffffff", bg="#081b33",
            font=("Arial", 27, "bold"), wraplength=850, justify="left"
        ).pack(anchor="w", pady=(8, 22))

    def render_title(self, slide):
        tk.Label(
            self.content, text="PHISHING", fg="#71d5ff", bg="#081b33",
            font=("Arial", 18, "bold")
        ).pack(anchor="w", pady=(60, 5))
        tk.Label(
            self.content, text=slide["title"], fg="#ffffff", bg="#081b33",
            font=("Arial", 38, "bold"), wraplength=850, justify="left"
        ).pack(anchor="w")
        tk.Label(
            self.content, text=slide["subtitle"], fg="#b7c8da", bg="#081b33",
            font=("Arial", 17), wraplength=850, justify="left"
        ).pack(anchor="w", pady=(18, 0))
        tk.Label(
            self.content, text="Use ← and → to navigate", fg="#6f8499", bg="#081b33",
            font=("Arial", 11)
        ).pack(anchor="w", pady=(55, 0))

    def render_bullets(self, slide):
        self.add_title(slide["title"])
        for bullet in slide["bullets"]:
            row = tk.Frame(self.content, bg="#081b33")
            row.pack(fill="x", pady=7)
            tk.Label(row, text="●", fg="#71d5ff", bg="#081b33", font=("Arial", 15)).pack(side="left", padx=(0, 12))
            tk.Label(
                row, text=bullet, fg="#e5edf5", bg="#081b33",
                font=("Arial", 14), wraplength=790, justify="left"
            ).pack(side="left", anchor="w")
        if slide.get("tip"):
            tip = tk.Frame(self.content, bg="#123454", padx=15, pady=12)
            tip.pack(fill="x", pady=(22, 0))
            tk.Label(tip, text="SAFETY TIP", fg="#71d5ff", bg="#123454", font=("Arial", 11, "bold")).pack(anchor="w")
            tk.Label(tip, text=slide["tip"], fg="#ffffff", bg="#123454", font=("Arial", 13), wraplength=780, justify="left").pack(anchor="w", pady=(5, 0))

    def render_case(self, slide):
        self.add_title(slide["title"])
        case = slide["case"]
        tk.Label(self.content, text="SCENARIO", fg="#71d5ff", bg="#081b33", font=("Arial", 11, "bold")).pack(anchor="w")
        tk.Label(self.content, text=case["scenario"], fg="#ffffff", bg="#081b33", font=("Arial", 15), wraplength=850, justify="left").pack(anchor="w", pady=(5, 15))
        tk.Label(self.content, text="RED FLAGS", fg="#ffb347", bg="#081b33", font=("Arial", 11, "bold")).pack(anchor="w")
        for clue in case["clues"]:
            tk.Label(self.content, text="• " + clue, fg="#e5edf5", bg="#081b33", font=("Arial", 13), wraplength=820, justify="left").pack(anchor="w", pady=3)
        response = tk.Frame(self.content, bg="#123454", padx=15, pady=12)
        response.pack(fill="x", pady=(18, 0))
        tk.Label(response, text="SAFE RESPONSE", fg="#71d5ff", bg="#123454", font=("Arial", 11, "bold")).pack(anchor="w")
        tk.Label(response, text=case["response"], fg="#ffffff", bg="#123454", font=("Arial", 13), wraplength=800, justify="left").pack(anchor="w", pady=(5, 0))

    def render_quiz(self):
        self.add_title("Quick Knowledge Check")
        if self.quiz_index >= len(QUIZZES):
            tk.Label(self.content, text=f"Score: {self.score}/{len(QUIZZES)}", fg="#71d5ff", bg="#081b33", font=("Arial", 28, "bold")).pack(anchor="w", pady=(18, 8))
            message = "Excellent—you have strong phishing awareness." if self.score == len(QUIZZES) else "Review the lessons and try again. The safest habit is to verify independently."
            tk.Label(self.content, text=message, fg="#ffffff", bg="#081b33", font=("Arial", 16), wraplength=850, justify="left").pack(anchor="w")
            ttk.Button(self.content, text="Restart Quiz", command=self.restart_quiz).pack(anchor="w", pady=25)
            return

        item = QUIZZES[self.quiz_index]
        tk.Label(self.content, text=f"Question {self.quiz_index + 1} of {len(QUIZZES)}", fg="#71d5ff", bg="#081b33", font=("Arial", 11, "bold")).pack(anchor="w")
        tk.Label(self.content, text=item["question"], fg="#ffffff", bg="#081b33", font=("Arial", 18, "bold"), wraplength=850, justify="left").pack(anchor="w", pady=(8, 18))
        self.quiz_var = tk.IntVar(value=-1)
        for i, option in enumerate(item["options"]):
            tk.Radiobutton(
                self.content, text=option, variable=self.quiz_var, value=i,
                fg="#e5edf5", bg="#081b33", selectcolor="#123454",
                activebackground="#081b33", activeforeground="#ffffff",
                font=("Arial", 13), wraplength=820, justify="left", anchor="w",
                command=lambda: self.set_quiz_answered(False)
            ).pack(fill="x", pady=5)
        ttk.Button(self.content, text="Check Answer", command=self.check_quiz).pack(anchor="w", pady=20)

    def set_quiz_answered(self, _value):
        self.quiz_answered = False

    def check_quiz(self):
        if self.quiz_answered:
            return
        selected = self.quiz_var.get()
        if selected < 0:
            messagebox.showwarning("Choose an answer", "Please select one answer before checking.")
            return
        item = QUIZZES[self.quiz_index]
        self.quiz_answered = True
        if selected == item["answer"]:
            self.score += 1
            messagebox.showinfo("Correct", item["feedback"])
        else:
            messagebox.showerror("Not quite", item["feedback"] + "\n\nReview the clues and choose the safest action.")
        self.quiz_index += 1
        self.render()

    def restart_quiz(self):
        self.quiz_index = 0
        self.score = 0
        self.quiz_answered = False
        self.render()

    def render_scenario(self):
        self.add_title("What Would You Do?")
        tk.Label(self.content, text="You receive a text: ‘Your parcel is held. Pay a small fee now at bit.ly/parcel-help.’", fg="#ffffff", bg="#081b33", font=("Arial", 16), wraplength=850, justify="left").pack(anchor="w", pady=(5, 20))
        tk.Label(self.content, text="Choose the safest response:", fg="#71d5ff", bg="#081b33", font=("Arial", 13, "bold")).pack(anchor="w")
        choices = [
            "Click the shortened link and pay",
            "Open the link in a private browser tab",
            "Ignore the text and use the carrier’s official app or known website",
            "Reply asking for more details",
        ]
        self.scenario_var = tk.IntVar(value=-1)
        for i, choice in enumerate(choices):
            tk.Radiobutton(
                self.content, text=choice, variable=self.scenario_var, value=i,
                fg="#e5edf5", bg="#081b33", selectcolor="#123454",
                activebackground="#081b33", activeforeground="#ffffff",
                font=("Arial", 13), wraplength=820, justify="left", anchor="w"
            ).pack(fill="x", pady=5)
        ttk.Button(self.content, text="Check Response", command=self.check_scenario).pack(anchor="w", pady=20)

    def check_scenario(self):
        choice = self.scenario_var.get()
        if choice < 0:
            messagebox.showwarning("Choose a response", "Please select one response.")
        elif choice == 2:
            messagebox.showinfo("Best response", "Correct. A shortened link hides the destination. Use the carrier’s official app or type the known website address yourself.")
        else:
            messagebox.showerror("Risky response", "That action could expose your payment details or credentials. Avoid shortened links and verify using the carrier’s official app or known website.")

    def previous(self):
        if self.slide_index > 0:
            self.slide_index -= 1
            self.render()

    def next(self):
        if self.slide_index < len(SLIDES) - 1:
            self.slide_index += 1
            self.render()
        else:
            messagebox.showinfo("Training complete", "You have completed the phishing awareness module. Stay alert and verify before you trust.")


if __name__ == "__main__":
    app = PhishingTraining()
    app.mainloop()
