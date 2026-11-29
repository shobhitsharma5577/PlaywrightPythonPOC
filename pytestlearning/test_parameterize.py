import  pytest

def get_data():
     return [
         ("test1@gmail.com","Test@123"),
         ("test2@gmail.com", "Test@123"),
         ("test3@gmail.com", "Test@123")
     ]

@pytest.mark.parametrize("username,password",get_data())
def test_multiuser(username,password):
    print(username,"----", password)