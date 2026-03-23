run: 
	python src/main.py

django: 
	cd ../../django/code-levels-railway/ && source /C/Users/adm/AppData/Local/pypoetry/Cache/virtualenvs/code-levels-railway-_1ITifYl-py3.14/Scripts/activate && python manage.py runserver

production:
	python src/main.py

freeze:
	pip freeze > requirements.txt

#? git
save:
	git add . && git commit

ready:
	git add . && git commit && git push

up:
	railway up

env:
	source .venv/Scripts/activate
