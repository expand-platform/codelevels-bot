run: 
	python src/main.py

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
