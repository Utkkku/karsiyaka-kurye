import pathlib
p = pathlib.Path(r"C:/Users/utkug/Desktop/maxijett-karsiyaka/index.html")
h = p.read_text(encoding="utf-8")
WA = "905550000000"

if "body.modal-open" not in h:
    h = h.replace(
        ".faq-item.active .faq-icon {\r\n            transform: rotate(180deg);\r\n        }\r\n    </style>",
        ".faq-item.active .faq-icon {\r\n            transform: rotate(180deg);\r\n        }\r\n\r\n        .animation-delay-2000 { animation-delay: 2s; }\r\n        .animation-delay-4000 { animation-delay: 4s; }\r\n\r\n        body.modal-open { overflow: hidden; }\r\n    </style>",
    )
    print("css")

if "mobileMenuBtn" not in h:
    nav_old = (
        "                    </a>\r\n"
        "                </div>\r\n"
        "            </motion>\r\n"
        "        </motion>\r\n"
        "    </nav>"
    ).replace("</motion>", "</div>")
    nav_new = (
        "                    </a>\r\n"
        "                </div>\r\n"
        "\r\n"
        '                <div class="flex md:hidden items-center gap-2">\r\n'
        '                    <button id="themeToggleMobile" type="button" aria-label="Tema değiştir" class="p-2 rounded-full hover:bg-gray-200 dark:hover:bg-gray-800 transition-colors">\r\n'
        '                        <i class="ph-fill ph-moon text-xl block dark:hidden"></i>\r\n'
        '                        <i class="ph-fill ph-sun text-xl hidden dark:block text-brand-yellow"></i>\r\n'
        "                    </button>\r\n"
        '                    <button id="mobileMenuBtn" type="button" aria-label="Menüyü aç" aria-expanded="false" class="p-2 rounded-full hover:bg-gray-200 dark:hover:bg-gray-800 transition-colors">\r\n'
        '                        <i class="ph-bold ph-list text-2xl" id="menuIconOpen"></i>\r\n'
        '                        <i class="ph-bold ph-x text-2xl hidden" id="menuIconClose"></i>\r\n'
        "                    </button>\r\n"
        "                </div>\r\n"
        "            </div>\r\n"
        "        </div>\r\n"
        "\r\n"
        '        <motion id="mobileMenu" class="hidden md:hidden border-t border-gray-200 dark:border-white/10 bg-white/95 dark:bg-brand-dark/95 backdrop-blur-lg">\r\n'
        '            <div class="px-6 py-4 flex flex-col gap-4">\r\n'
        '                <a href="#partnerler" class="mobile-nav-link text-base font-medium hover:text-brand-yellow transition-colors py-2">Partnerlerimiz</a>\r\n'
        '                <a href="#aramiza-katil" class="mobile-nav-link text-base font-medium hover:text-brand-yellow transition-colors py-2">Aramıza Katıl</a>\r\n'
        '                <a href="#sss" class="mobile-nav-link text-base font-medium hover:text-brand-yellow transition-colors py-2">SSS</a>\r\n'
        '                <a href="#aramiza-katil" class="mobile-nav-link bg-brand-yellow text-black px-6 py-3 rounded-full font-semibold text-center hover:bg-yellow-500 transition-colors">Hemen Başvur</a>\r\n'
        "            </div>\r\n"
        "        </div>\r\n"
        "    </nav>"
    ).replace('<motion id="mobileMenu"', '<motion id="mobileMenu"').replace('<motion id="mobileMenu"', '<div id="mobileMenu"')
    idx = h.rfind("    </nav>", 0, h.find("<!-- Hero Section -->"))
    if idx != -1 and nav_old in h:
        h = h.replace(nav_old, nav_new, 1)
        print("nav")
    else:
        print("nav fail", nav_old in h)

old_theme = (
    "        const themeToggleBtn = document.getElementById('themeToggle');\r\n"
    "        const htmlElement = document.documentElement;\r\n"
    "\r\n"
    "        themeToggleBtn.addEventListener('click', () => {\r\n"
    "            htmlElement.classList.toggle('dark');\r\n"
    "        });"
)
new_theme = (
    "        const THEME_KEY = 'maxijett-theme';\r\n"
    "        const htmlElement = document.documentElement;\r\n"
    "        const themeToggleBtn = document.getElementById('themeToggle');\r\n"
    "        const themeToggleMobile = document.getElementById('themeToggleMobile');\r\n"
    "\r\n"
    "        function applyTheme(dark) {\r\n"
    "            htmlElement.classList.toggle('dark', dark);\r\n"
    "            localStorage.setItem(THEME_KEY, dark ? 'dark' : 'light');\r\n"
    "        }\r\n"
    "\r\n"
    "        const saved = localStorage.getItem(THEME_KEY);\r\n"
    "        if (saved === 'light') applyTheme(false);\r\n"
    "        else if (saved === 'dark') applyTheme(true);\r\n"
    "\r\n"
    "        function toggleTheme() {\r\n"
    "            applyTheme(!htmlElement.classList.contains('dark'));\r\n"
    "        }\r\n"
    "\r\n"
    "        themeToggleBtn.addEventListener('click', toggleTheme);\r\n"
    "        if (themeToggleMobile) themeToggleMobile.addEventListener('click', toggleTheme);\r\n"
    "\r\n"
    "        const mobileMenuBtn = document.getElementById('mobileMenuBtn');\r\n"
    "        const mobileMenu = document.getElementById('mobileMenu');\r\n"
    "        const menuIconOpen = document.getElementById('menuIconOpen');\r\n"
    "        const menuIconClose = document.getElementById('menuIconClose');\r\n"
    "\r\n"
    "        function setMobileMenu(open) {\r\n"
    "            if (!mobileMenu || !mobileMenuBtn) return;\r\n"
    "            mobileMenu.classList.toggle('hidden', !open);\r\n"
    "            mobileMenuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');\r\n"
    "            if (menuIconOpen) menuIconOpen.classList.toggle('hidden', open);\r\n"
    "            if (menuIconClose) menuIconClose.classList.toggle('hidden', !open);\r\n"
    "        }\r\n"
    "\r\n"
    "        if (mobileMenuBtn) {\r\n"
    "            mobileMenuBtn.addEventListener('click', () => {\r\n"
    "                setMobileMenu(mobileMenu.classList.contains('hidden'));\r\n"
    "            });\r\n"
    "        }\r\n"
    "\r\n"
    "        document.querySelectorAll('.mobile-nav-link').forEach((link) => {\r\n"
    "            link.addEventListener('click', () => setMobileMenu(false));\r\n"
    "        });"
)
if old_theme in h:
    h = h.replace(old_theme, new_theme)
    print("theme")

if "modal-open" not in h or "document.body.classList.add('modal-open')" not in h:
    h = h.replace(
        "            setTimeout(() => {\r\n                modal.classList.remove('opacity-0');",
        "            document.body.classList.add('modal-open');\r\n            setTimeout(() => {\r\n                modal.classList.remove('opacity-0');",
    )
    h = h.replace(
        "                modal.classList.add('hidden');\r\n            }, 300);",
        "                modal.classList.add('hidden');\r\n                document.body.classList.remove('modal-open');\r\n            }, 300);",
    )
    print("modal")

from urllib.parse import quote
wa = f"https://wa.me/{WA}?text={quote('Merhaba, MaxiJett Karşıyaka başvurusu yapmak istiyorum.')}"
btn_old = (
    '<button class="w-full py-3 rounded-xl border-2 border-brand-yellow text-brand-yellow font-bold hover:bg-brand-yellow hover:text-black transition-colors">\r\n'
    "                            Hemen Başvur\r\n"
    "                        </button>"
)
btn_new = (
    f'<a href="{wa}" target="_blank" rel="noopener noreferrer" class="w-full py-3 rounded-xl border-2 border-brand-yellow text-brand-yellow font-bold hover:bg-brand-yellow hover:text-black transition-colors flex items-center justify-center gap-2">\r\n'
    '                            <i class="ph-fill ph-whatsapp-logo"></i> Hemen Başvur\r\n'
    "                        </a>"
)
while btn_old in h:
    h = h.replace(btn_old, btn_new)
print("wa")

h = h.replace(
    '<span class="text-xs mt-1 block">Bu bir demo prototipidir.</span>',
    '<span class="text-xs mt-1 block text-gray-500">Karşıyaka · İzmir</span>',
)

p.write_text(h, encoding="utf-8", newline="\r\n")
print("done")