import pathlib
from urllib.parse import quote
p = pathlib.Path(r"C:/Users/utkug/Desktop/maxijett-karsiyaka/index.html")
h = p.read_text(encoding="utf-8")
WA = "905550000000"
if "body.modal-open" not in h:
    h = h.replace(
        ".faq-item.active .faq-icon {\n            transform: rotate(180deg);\n        }\n    </style>",
        ".faq-item.active .faq-icon {\n            transform: rotate(180deg);\n        }\n\n        .animation-delay-2000 { animation-delay: 2s; }\n        .animation-delay-4000 { animation-delay: 4s; }\n\n        body.modal-open { overflow: hidden; }\n    </style>",
    )
    print("css")
old_theme = "        const themeToggleBtn = document.getElementById('themeToggle');\n        const htmlElement = document.documentElement;\n\n        themeToggleBtn.addEventListener('click', () => {\n            htmlElement.classList.toggle('dark');\n        });"
new_theme = """        const THEME_KEY = 'maxijett-theme';
        const htmlElement = document.documentElement;
        const themeToggleBtn = document.getElementById('themeToggle');
        const themeToggleMobile = document.getElementById('themeToggleMobile');

        function applyTheme(dark) {
            htmlElement.classList.toggle('dark', dark);
            localStorage.setItem(THEME_KEY, dark ? 'dark' : 'light');
        }

        const saved = localStorage.getItem(THEME_KEY);
        if (saved === 'light') applyTheme(false);
        else if (saved === 'dark') applyTheme(true);

        function toggleTheme() {
            applyTheme(!htmlElement.classList.contains('dark'));
        }

        themeToggleBtn.addEventListener('click', toggleTheme);
        if (themeToggleMobile) themeToggleMobile.addEventListener('click', toggleTheme);

        const mobileMenuBtn = document.getElementById('mobileMenuBtn');
        const mobileMenu = document.getElementById('mobileMenu');
        const menuIconOpen = document.getElementById('menuIconOpen');
        const menuIconClose = document.getElementById('menuIconClose');

        function setMobileMenu(open) {
            if (!mobileMenu || !mobileMenuBtn) return;
            mobileMenu.classList.toggle('hidden', !open);
            mobileMenuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
            if (menuIconOpen) menuIconOpen.classList.toggle('hidden', open);
            if (menuIconClose) menuIconClose.classList.toggle('hidden', !open);
        }

        if (mobileMenuBtn) {
            mobileMenuBtn.addEventListener('click', () => {
                setMobileMenu(mobileMenu.classList.contains('hidden'));
            });
        }

        document.querySelectorAll('.mobile-nav-link').forEach((link) => {
            link.addEventListener('click', () => setMobileMenu(false));
        });"""
if old_theme in h:
    h = h.replace(old_theme, new_theme)
    print("theme")
if "document.body.classList.add('modal-open')" not in h:
    h = h.replace("            setTimeout(() => {\n                modal.classList.remove('opacity-0');", "            document.body.classList.add('modal-open');\n            setTimeout(() => {\n                modal.classList.remove('opacity-0');")
    h = h.replace("                modal.classList.add('hidden');\n            }, 300);", "                modal.classList.add('hidden');\n                document.body.classList.remove('modal-open');\n            }, 300);")
    print("modal")
wa = "https://wa.me/" + WA + "?text=" + quote("Merhaba, MaxiJett Kar\u015f\u0131yaka ba\u015fvurusu yapmak istiyorum.")
btn_old = '<button class="w-full py-3 rounded-xl border-2 border-brand-yellow text-brand-yellow font-bold hover:bg-brand-yellow hover:text-black transition-colors">\n                            Hemen Ba\u015fvur\n                        </button>'
btn_new = '<a href="' + wa + '" target="_blank" rel="noopener noreferrer" class="w-full py-3 rounded-xl border-2 border-brand-yellow text-brand-yellow font-bold hover:bg-brand-yellow hover:text-black transition-colors flex items-center justify-center gap-2">\n                            <i class="ph-fill ph-whatsapp-logo"></i> Hemen Ba\u015fvur\n                        </a>'
n = 0
while btn_old in h:
    h = h.replace(btn_old, btn_new, 1)
    n += 1
if n: print("wa", n)
p.write_text(h, encoding="utf-8")
print("done")