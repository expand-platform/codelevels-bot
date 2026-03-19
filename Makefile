run: 
	python src/main.py

django: 
	cd ../../services/django/code-levels-railway/ && source /C/Users/Damir/AppData/Local/pypoetry/Cache/virtualenvs/code-levels-railway-MaUt36bW-py3.13/Scripts/activate && python manage.py runserver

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
