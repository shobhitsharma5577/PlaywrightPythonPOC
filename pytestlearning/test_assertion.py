
import pytest_check as check

def test_validate_title():

    expected_title= "Google.com"
    actual_title = "Gmail.com"
    title = "This is Gmail string"


    # assert  expected_title == actual_titile,"Titles are not matching"   # To compare actual and expected results with failure message
    # assert "Gmail" in title, "Gmail does not exists in titles"    # To validate a particular substring exist in string with failure messgae
    # assert False,"Forcefully failing Test case"  # To validate presense  of element or return true or false on condition matching
    # check.equal(expected_title, actual_titile,"Titles are not matching")

    check.equal(expected_title, actual_title, "Titles are not matching")
    check.is_in("Gmail", title, "Gmail does not exist in title string")
    check.is_true(False, "Forcefully failing test case")  # Mimics a failed element check