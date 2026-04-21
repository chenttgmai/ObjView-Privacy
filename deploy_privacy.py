import os
import shutil

app_name = 'ObjView'
support_email = 'chenttgmai@gmail.com'
# 50 locales list
locales = [
    'ar-SA', 'bn', 'ca', 'zh-Hans', 'zh-Hant', 'hr', 'cs', 'da', 'nl-NL', 'en-AU',
    'en-CA', 'en-GB', 'en-US', 'fi', 'fr-FR', 'fr-CA', 'de-DE', 'el', 'gu', 'he',
    'hi', 'hu', 'id', 'it', 'ja', 'kn', 'ko', 'ms', 'ml', 'mr', 'no', 'or', 'pl',
    'pt-BR', 'pt-PT', 'pa', 'ro', 'ru', 'sk', 'sl', 'es-MX', 'es-ES', 'sv', 'ta',
    'te', 'th', 'tr', 'uk', 'ur', 'vi'
]

# This script can be used to manually sync or by generate_aso.py content
# For URL syncing to fastlane:
base_url = 'https://chenttgmai.github.io/ObjView-Privacy'
metadata_dir = 'fastlane/metadata'

if not os.path.exists(metadata_dir):
    print(f"⚠️ {metadata_dir} not found. Run generate_aso.py first.")
else:
    for lang in locales:
        lang_path = os.path.join(metadata_dir, lang)
        if os.path.isdir(lang_path):
            url = f'{base_url}/privacy_{lang}.html'
            with open(os.path.join(lang_path, 'privacy_url.txt'), 'w', encoding='utf-8') as f:
                f.write(url)
            with open(os.path.join(lang_path, 'support_url.txt'), 'w', encoding='utf-8') as f:
                f.write(url)
            print(f'✅ Updated {lang} URLs')
