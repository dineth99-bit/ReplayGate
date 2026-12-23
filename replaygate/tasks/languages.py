"""Localized resources for rendering structured cases.

The non-English strings were drafted with an LLM by a non-native author and reviewed by three LLMs
(data/translation_review/, Appendix C). No native speaker has checked them; human_audit/ holds the
sheets for such a check, and `export-validation` writes review sheets for new strings.
Templates avoid constructions that need gender or noun-class agreement with names;
where agreement with an object is unavoidable, the object entry carries the agreeing form
(Spanish "cuantos", Swahili "ngapi", Hindi oblique forms "sg_obl"/"pl_obl" before postpositions).

To add a language: add an entry to every dict below and to the templates in
arithmetic.py / lookup.py. Index positions in NAMES and OBJECTS are aligned across
languages so a case renders as the same problem everywhere (index 0 = apple, ...).
"""

LANGUAGE_INFO = {
    "en": {"name": "English", "resource": "high", "script": "Latin"},
    "es": {"name": "Spanish", "resource": "high", "script": "Latin"},
    "zh": {"name": "Chinese (Simplified)", "resource": "high", "script": "Han"},
    "hi": {"name": "Hindi", "resource": "mid", "script": "Devanagari"},
    "sw": {"name": "Swahili", "resource": "low", "script": "Latin"},
}
LANGUAGES = list(LANGUAGE_INFO)

NAMES = {
    "en": ["Emma", "Liam", "Olivia", "Noah", "Ava", "Ethan"],
    "es": ["Lucía", "Mateo", "Sofía", "Diego", "Valentina", "Javier"],
    "zh": ["小明", "小红", "李华", "王芳", "张伟", "刘洋"],
    "hi": ["राम", "सीता", "अमित", "प्रिया", "राहुल", "अनीता"],
    "sw": ["Juma", "Amina", "Baraka", "Neema", "Hamisi", "Zawadi"],
}

# Aligned: 0 apple, 1 banana, 2 mango, 3 pen. Hindi nouns are all masculine (verb agreement).
OBJECTS = {
    "en": [{"sg": "apple", "pl": "apples"}, {"sg": "banana", "pl": "bananas"},
           {"sg": "mango", "pl": "mangoes"}, {"sg": "pen", "pl": "pens"}],
    "es": [{"sg": "manzana", "pl": "manzanas", "cuantos": "Cuántas", "cuantos_lc": "cuántas"},
           {"sg": "plátano", "pl": "plátanos", "cuantos": "Cuántos", "cuantos_lc": "cuántos"},
           {"sg": "mango", "pl": "mangos", "cuantos": "Cuántos", "cuantos_lc": "cuántos"},
           {"sg": "bolígrafo", "pl": "bolígrafos", "cuantos": "Cuántos", "cuantos_lc": "cuántos"}],
    "zh": [{"obj": "苹果", "clf": "个"}, {"obj": "香蕉", "clf": "根"},
           {"obj": "芒果", "clf": "个"}, {"obj": "钢笔", "clf": "支"}],
    "hi": [{"sg": "सेब", "sg_obl": "सेब", "pl": "सेब", "pl_obl": "सेबों"},
           {"sg": "केला", "sg_obl": "केले", "pl": "केले", "pl_obl": "केलों"},
           {"sg": "आम", "sg_obl": "आम", "pl": "आम", "pl_obl": "आमों"},
           {"sg": "पेन", "sg_obl": "पेन", "pl": "पेन", "pl_obl": "पेनों"}],
    "sw": [{"sg": "tufaha", "pl": "matufaha", "ngapi": "mangapi"},
           {"sg": "ndizi", "pl": "ndizi", "ngapi": "ngapi"},
           {"sg": "embe", "pl": "maembe", "ngapi": "mangapi"},
           {"sg": "kalamu", "pl": "kalamu", "ngapi": "ngapi"}],
}

# Prompt = variant + answer-format line.
#   variants: v1 = direct, v2 = step by step
#   formats:  final (+ digits for integers), choice (A-D options), span (copy from the passage)
INSTRUCTIONS = {
    "en": {"v1": "Answer the question.", "v2": "Solve the problem step by step.",
           "final": 'Write the final answer after "####".', "digits": "Write numbers with the digits 0-9.",
           "choice": 'After "####", write only the letter of the correct option (A, B, C or D).',
           "span": 'After "####", copy the exact words from the passage that answer the question.'},
    "es": {"v1": "Responde a la pregunta.", "v2": "Resuelve el problema paso a paso.",
           "final": 'Escribe la respuesta final después de "####".', "digits": "Escribe los números con las cifras 0-9.",
           "choice": 'Después de "####", escribe solo la letra de la opción correcta (A, B, C o D).',
           "span": 'Después de "####", copia las palabras exactas del texto que responden a la pregunta.'},
    "zh": {"v1": "回答下面的问题。", "v2": "请一步一步地解题。",
           "final": "在“####”之后写出最终答案。", "digits": "数字请用阿拉伯数字0-9书写。",
           "choice": "在“####”之后只写出正确选项的字母（A、B、C 或 D）。",
           "span": "在“####”之后，照抄文章中回答该问题的原文词语。"},
    "hi": {"v1": "प्रश्न का उत्तर दीजिए।", "v2": "समस्या को चरण-दर-चरण हल कीजिए।",
           "final": 'अंतिम उत्तर "####" के बाद लिखिए।', "digits": "संख्याएँ 0-9 अंकों में लिखिए।",
           "choice": '"####" के बाद केवल सही विकल्प का अक्षर (A, B, C या D) लिखिए।',
           "span": '"####" के बाद अनुच्छेद से वे सटीक शब्द लिखिए जो प्रश्न का उत्तर देते हैं।'},
    "sw": {"v1": "Jibu swali.", "v2": "Tatua tatizo hatua kwa hatua.",
           "final": 'Andika jibu la mwisho baada ya "####".', "digits": "Andika namba kwa tarakimu 0-9.",
           "choice": 'Baada ya "####", andika herufi ya chaguo sahihi pekee (A, B, C au D).',
           "span": 'Baada ya "####", nakili maneno halisi kutoka kwenye kifungu yanayojibu swali.'},
}

LABELS = {
    "en": {"question": "Question:", "records": "Records:", "passage": "Passage:", "options": "Options:"},
    "es": {"question": "Pregunta:", "records": "Registros:", "passage": "Texto:", "options": "Opciones:"},
    "zh": {"question": "问题：", "records": "记录：", "passage": "文章：", "options": "选项："},
    "hi": {"question": "प्रश्न:", "records": "अभिलेख:", "passage": "अनुच्छेद:", "options": "विकल्प:"},
    "sw": {"question": "Swali:", "records": "Kumbukumbu:", "passage": "Kifungu:", "options": "Chaguo:"},
}

# Languages written without spaces between words: passages are joined without separators and
# lexical retrieval uses character bigrams instead of words.
NO_SPACE_LANGUAGES = {"zh", "ja", "th"}
