import  pytest

 #  At function level : If want to trigger code  before Each test case executed , we can do this with help of test  fixture
def setup_function(function):
    print("Launching Browser")

#  At module level : If want to trigger code  before Each test case executed , we can do this with help of test  fixture
def setup_module(module):
    print("Creating DB connection")

def test_dologin():
    print("Executing Login Test case")

def test_user_registration():
    print("Executing registration Test case")

#  At Module level : If want to trigger code  After Each test case executed , we can do this with help of test  fixture
def teardown_function(function):
    print("closing Browser")

def teardown_module(module):
    print("Closing DB connection")



