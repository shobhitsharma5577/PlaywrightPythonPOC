
import  pytest

# if we want to run testcase in group we will user user defined markers

@pytest.mark.functional
def test_dologin():
    print("Executing Login Test case")

@pytest.mark.regression
def test_user_registration():
    print("Executing registration Test case")

@pytest.mark.functional
def test_compose_email():
    print("Executing compose Email Test case")

# Use this marker we can skip test
@pytest.mark.skip
def test_skip():
    print("skipping Test case")