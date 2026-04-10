from behave import *
import requests
import os
import json

PORT = os.getenv("PORT")

@given('I am "{I}" challenging "{them}" with "{movement}"')
def challenge(context, I, them, movement):
	payload = {"movement": movement}
	context.I = I
	context.movement = movement
	response = requests.post(f"http://localhost:{PORT}/api/v1/player/{I}/challenge/{them}", json=payload).json()
	context.matchId = response["id"]

@when('I use the match id to get the match')
def get_the_match(context):
	context.response = requests.get(f"http://localhost:{PORT}/api/v1/player/{context.I}/match/{context.matchId}")
		
@when('I play the rest of the pastor as we play')
def pastor(context):
	payloads = [{"movement": "h7h6"},{"movement": "d1f3"}, {"movement": "a6a5"},{"movement": "f1c4"}, {"movement": "a7a6"}]
	while len(payloads) > 0:
		response = requests.post(f"http://localhost:{PORT}/api/v1/player/{context.I}/match/{context.matchId}/move", json=payloads.pop())
		print(response.json())
		assert response.json()["winner"] == None
		assert response.json()["legal"] == True
	payload = {"movement": "f3f7"}
	requests.post(f"http://localhost:{PORT}/api/v1/player/{context.I}/match/{context.matchId}/move", json=payload)
		
@when('I play a wrong pastor as we play')
def pastor(context):
	payloads = [{"movement": "h7h6"},{"movement": "d1f3"}, {"movement": "a7a6"}]
	while len(payloads) > 0:
		response = requests.post(f"http://localhost:{PORT}/api/v1/player/{context.I}/match/{context.matchId}/move", json=payloads.pop())
		print(response.json())
		assert response.json()["winner"] == None
		assert response.json()["legal"] == True
	payload = {"movement": "f3f7"}
	requests.post(f"http://localhost:{PORT}/api/v1/player/{context.I}/match/{context.matchId}/move", json=payload)
		
@when('I resign')
def pastor(context):
	context.response = requests.post(f"http://localhost:{PORT}/api/v1/player/{context.I}/match/{context.matchId}/resign")

@then('I can see my movement and the board with it')
def get_valid_board(context):
	assert context.movement in context.response.json()["movements"]

@then('I can not see my movement and the board with it')
def get_invalid_board(context):
	assert not context.movement in context.response.json()["movements"]

@then('I can verify the winner is "{winner}"')
def get_invalid_board(context, winner):
	assert context.response.json()["winner"] == winner

@then('I can verify the winner is nobody')
def get_invalid_board(context):
	assert context.response.json()["winner"] == None