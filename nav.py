# -*- coding: utf-8 -*-
import pathlib

p = pathlib.Path(r"C:/Users/utkug/Desktop/maxijett-karsiyaka/index.html")
h = p.read_text(encoding="utf-8")

if "mobileMenuBtn" in h:
    print("skip")
    raise SystemExit(0)

desktop_end = (
    '                    <a href="#aramiza-katil" class="bg-brand-yellow text-black px-6 py-2.5 rounded-full font-semibold hover:bg-yellow-500 hover:scale-105 transition-all shadow-[0_0_15px_rgba(250,204,21,0.4)]">\n'
    "                        Hemen Ba\u015fvur\n"
    "                    </a>\n"
    "                </div>"
)

mobile_row = "\n\n" + "\n".join([
    '                <div class="flex md:hidden items-center gap-2">',
    '                    <button id="themeToggleMobile" type="button" aria-label="Tema de\u011fi\u015ftir" class="p-2 rounded-full hover:bg-gray-200 dark:hover:bg-gray-800 transition-colors">',
    '                        <i class="ph-fill ph-moon text-xl block dark:hidden"></i>',
    '                        <i class="ph-fill ph-sun text-xl hidden dark:block text-brand-yellow"></i>',
    "                    </button>",
    '                    <button id="mobileMenuBtn" type="button" aria-label="Men\u00fcy\u00fc a\u00e7" aria-expanded="false" class="p-2 rounded-full hover:bg-gray-200 dark:hover:bg-gray-800 transition-colors">',
    '                        <i class="ph-bold ph-list text-2xl" id="menuIconOpen"></i>',
    '                        <i class="ph-bold ph-x text-2xl hidden" id="menuIconClose"></i>',
    "                    </button>",
    "                </div>",
])

mobile_panel = "\n\n" + "\n".join([
    '        <div id="mobileMenu" class="hidden md:hidden border-t border-gray-200 dark:border-white/10 bg-white/95 dark:bg-brand-dark/95 backdrop-blur-lg">',
    '            <div class="px-6 py-4 flex flex-col gap-4">',
    '                <a href="#partnerler" class="mobile-nav-link text-base font-medium hover:text-brand-yellow transition-colors py-2">Partnerlerimiz</a>',
    '                <a href="#aramiza-katil" class="mobile-nav-link text-base font-medium hover:text-brand-yellow transition-colors py-2">Aram\u0131za Kat\u0131l</a>',
    '                <a href="#sss" class="mobile-nav-link text-base font-medium hover:text-brand-yellow transition-colors py-2">SSS</a>',
    '                <a href="#aramiza-katil" class="mobile-nav-link bg-brand-yellow text-black px-6 py-3 rounded-full font-semibold text-center hover:bg-yellow-500 transition-colors">Hemen Ba\u015fvur</a>',
    "            </div>",
    "        </div>",
])

if desktop_end not in h:
    print("fail desktop_end")
    raise SystemExit(1)

h = h.replace(desktop_end, desktop_end + mobile_row, 1)

nav_close = "        </div>\n    </nav>\n\n    <!-- Hero Section -->"
if nav_close not in h:
    print("fail nav_close")
    raise SystemExit(1)

h = h.replace(nav_close, "        </div>" + mobile_panel + "\n    </nav>\n\n    <!-- Hero Section -->", 1)

p.write_text(h, encoding="utf-8")
print("nav ok")
