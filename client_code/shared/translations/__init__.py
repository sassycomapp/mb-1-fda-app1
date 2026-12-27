"""Every fixed text is a phrase key; the text of each language is in its own file."""
from .en import PHRASES as EN
from .fr import PHRASES as FR
from .es import PHRASES as ES
from .de import PHRASES as DE
from .it import PHRASES as IT

LANGUAGES = {"en": EN, "fr": FR, "es": ES, "de": DE, "it": IT}

# The component properties that hold visible text.
_TEXT_PROPERTIES = ("text", "placeholder", "tooltip", "title", "label", "content", "subtitle", "headline",
                    "supporting_text", "overline", "trailing_text", "navigation_label")

_language = "en"


def set_language(code):
  global _language
  _language = code if code in LANGUAGES else "en"


def t(key, **values):
  """The text of a phrase key: in the current language, else English, else the key."""
  text = LANGUAGES[_language].get(key) or EN.get(key, key)
  for name, value in values.items():
    text = text.replace("{" + name + "}", str(value))
  return text


def translate_form(form):
  """Replace every phrase key shown on a form with its text."""
  # A form that uses a layout is not a container itself: its components sit in the layout's slots.
  _translate(form if hasattr(form, "get_components") else form.layout)


def _translate(container):
  for child in container.get_components():
    for name in _TEXT_PROPERTIES:
      value = getattr(child, name, None)
      if isinstance(value, str) and value in EN:
        setattr(child, name, t(value))
    if hasattr(child, "get_components"):
      _translate(child)
