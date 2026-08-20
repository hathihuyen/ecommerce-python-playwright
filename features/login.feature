@smoke @login
Feature: Login Functionality

@happyPath
Scenario: User logs in with valid credentials
	Given the user navigates to the login page
	When the user enters the test credentials
	And clicks the login button
