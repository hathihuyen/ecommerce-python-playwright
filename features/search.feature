@regression @search
Feature: Login and Product Search

Background:
    Given the user navigates to the login page
	When the user enters the test credentials
	And clicks the login button

@happyPath
Scenario Outline: Search with iMac product
    When the user searches for text "iMac"
    Then the search results should display product "iMac"
