import  pytest

# This is fixture decorator , which will call based defined scope i.e once per test file
@pytest.fixture(scope='module')
def setup():
    print("Creating DB connection")

    yield
    print("Closing DB connection")

@pytest.fixture(scope='function')
def before():
    print("launching browser")
    yield
    print("Closing browser")

# This is fixture decorator , which will call based defined scope i.e  once per all the test file
@pytest.fixture(scope='session')
def report_generate():
    print("launching browser")
    yield
    print("Closing browser")