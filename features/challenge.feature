Feature: challenge
	I challenge someone else to play a match of chess

	Scenario: Ordinary opening
		Given I am "Michael" challenging "Suzan" with "e2e4"
		When I use the match id to get the match
		Then I can see my movement and the board with it

	Scenario: Invalid opening
		Given I am "Michael" challenging "Suzan" with "b1d3"
		When I use the match id to get the match
		Then I can not see my movement and the board with it
