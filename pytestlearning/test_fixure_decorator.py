import pytest

# which fixture we want to call for fucntion we will mention like below
# def test_dologin(before,setup):
#     print("Executing Login Test case")
#
# def test_user_registration(before,setup):
#     print("Executing registration Test case")

@pytest.mark.usefixtures("setup","before")
def test_dologin():
    print("Executing Login Test case")

@pytest.mark.usefixtures("setup","before")
def test_user_registration():
    print("Executing registration Test case")