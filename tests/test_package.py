import antiyoke

def test_package_is_importable():
    assert antiyoke.__name__=="antiyoke"
    
def test_package_has_correct_version():
    assert antiyoke.__version__ == "0.1.0"