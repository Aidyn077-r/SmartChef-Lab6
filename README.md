# SmartChef Lab 6
Жаңадан жасалған оқу DEMO жобасы. Gemini live қосылмаған; тұрақты салат фикстурасы қолданылады. Бұрынғы Lab5 архиві қолжетімсіз, модель үлгісі қайта жасалды.

Windows PowerShell:
```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```
http://127.0.0.1:8000/

Тексеру: `python manage.py check`, `python manage.py test recipes`, `python manage.py makemigrations --check --dry-run`.

|Тест|Күтілетін нәтиже|Нақты нәтиже|
|---|---|---|
|T1|Жаңа рецепт сақтау және ашу|Django тесті орындалмады|
|T2|Қате JSON қабылданбайды|Django тесті орындалмады|
|T3|Ескі мәтін сақталады|Django тесті орындалмады|
|T4|Бір қадам, қос басу|Браузерде тексерілмеді|
|T5|Артқа және растау|Браузерде тексерілмеді|
|T6|Шығу, қайта бастау|Браузерде тексерілмеді|
|T7|KK/RU, 375px, escaping|Браузерде тексерілмеді|
|T8|Каталог, іздеу, Git ignore|Django/Git тексеруі орындалмады|

GitHub: жеке Private smartchef репозиторийін жасаңыз. `git init -b main`, `git add .`, `git diff --staged`, `git commit -m "Add SmartChef demo"`, `git switch -c feature/cooking-mode`. Бұл жаңа жоба болғандықтан шынайы Lab5 baseline жоқ. Өз өзгерістеріңізді бөлек commit жасаңыз. `git remote add origin https://github.com/YOUR_ACCOUNT/smartchef.git` (origin жоқ болса), `git push -u origin main`, `git push -u origin feature/cooking-mode`. GitHub push жасалмаған.
