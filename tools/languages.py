LANGUAGES = {
    "ar": ("Arabic", "العربية", ["zero", "one", "two", "few", "many", "other"]),
    "ca": ("Catalan", "Català", ["one", "other"]),
    "cs": ("Czech", "Čeština", ["one", "few", "many", "other"]),
    "da": ("Danish", "Dansk", ["one", "other"]),
    "de": ("German", "Deutsch", ["one", "other"]),
    "el": ("Greek", "Ελληνικά", ["one", "other"]),
    "es": ("Spanish", "Español", ["one", "other"]),
    "fi": ("Finnish", "Suomi", ["one", "other"]),
    "fr": ("French", "Français", ["one", "other"]),
    "he": ("Hebrew", "עברית", ["one", "two", "other"]),
    "hi": ("Hindi", "हिन्दी", ["one", "other"]),
    "hr": ("Croatian", "Hrvatski", ["one", "few", "other"]),
    "hu": ("Hungarian", "Magyar", ["one", "other"]),
    "id": ("Indonesian", "Bahasa Indonesia", ["other"]),
    "it": ("Italian", "Italiano", ["one", "other"]),
    "ja": ("Japanese", "日本語", ["other"]),
    "ko": ("Korean", "한국어", ["other"]),
    "ms": ("Malay", "Bahasa Melayu", ["other"]),
    "nb": ("Norwegian Bokmål", "Norsk bokmål", ["one", "other"]),
    "nl": ("Dutch", "Nederlands", ["one", "other"]),
    "pl": ("Polish", "Polski", ["one", "few", "many", "other"]),
    "pt-BR": ("Portuguese, Brazil", "Português (Brasil)", ["one", "other"]),
    "pt-PT": ("Portuguese, Portugal", "Português (Portugal)", ["one", "other"]),
    "ro": ("Romanian", "Română", ["one", "few", "other"]),
    "ru": ("Russian", "Русский", ["one", "few", "many", "other"]),
    "sk": ("Slovak", "Slovenčina", ["one", "few", "many", "other"]),
    "sv": ("Swedish", "Svenska", ["one", "other"]),
    "th": ("Thai", "ไทย", ["other"]),
    "tr": ("Turkish", "Türkçe", ["one", "other"]),
    "uk": ("Ukrainian", "Українська", ["one", "few", "many", "other"]),
    "vi": ("Vietnamese", "Tiếng Việt", ["other"]),
    "zh-Hans": ("Chinese, Simplified", "简体中文", ["other"]),
    "zh-Hant": ("Chinese, Traditional", "繁體中文", ["other"]),
}


def english_name(code):
    return LANGUAGES[code][0]


def native_name(code):
    return LANGUAGES[code][1]


def plural_categories(code):
    return LANGUAGES[code][2]
