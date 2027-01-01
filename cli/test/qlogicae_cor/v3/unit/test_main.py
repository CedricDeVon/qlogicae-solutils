
def test_me():
    from qlogicae_cor.v3.library.singleton_manager import SingletonManager

    a = SingletonManager().read_singleton(SingletonManager())
    b = SingletonManager().read_singleton(SingletonManager())

    assert a == b

