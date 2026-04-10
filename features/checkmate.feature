Feature: I resign
	Scenario: Ordinary opening
		Given I am "Michael" challenging "Suzan" with "e2e4"
		When I play the rest of the pastor as we play
		And I use the match id to get the match
		Then I can verify the winner is "Michael"

	Scenario: Ordinary opening
		Given I am "Michael" challenging "Suzan" with "e2e4"
		When I play a wrong pastor as we play
		And I use the match id to get the match
		Then I can verify the winner is nobody
