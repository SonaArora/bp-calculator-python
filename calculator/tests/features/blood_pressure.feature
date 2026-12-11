Feature: Blood pressure category
    As a user
    I want to enter my blood pressure
    So that I know which category it is in

    Scenario Outline: Valid reading shows its category
        Given I am on calculator page
        When I submit systolic <systolic> and diastolic <diastolic>
        Then the category is "<message>"

        Examples:
            | systolic | diastolic | message                 |
            | 150      | 95        | High Blood Pressure     |
            | 130      | 85        | Pre-High Blood Pressure |
            | 110      | 70        | Ideal Blood Pressure    |
            | 85       | 55        | Low Blood Pressure      |

    Scenario: Out-of-range value shows an error
        Given I am on calculator page
        When I submit systolic 200 and diastolic 60
        Then I see "Invalid Systolic Value"
        And no category is shown

    Scenario: Systolic not above diastolic shows an error
        Given I am on calculator page
        When I submit systolic 80 and diastolic 90
        Then I see "Systolic must be greater than Diastolic"
        And no category is shown

    Scenario: A result can be emailed
        Given I am on calculator page
        When I submit systolic 150 and diastolic 95
        Then I see "Do you want to email your result?"