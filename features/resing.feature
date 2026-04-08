Feature: I resign
	Scenario: Ordinary opening
		Given I am "Michael" challenging "Suzan" with "e2e4"
		When I resign
		Then I can verify the winner is "Suzan"
                
