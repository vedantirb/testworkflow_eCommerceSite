from dataModel import register_page

class TestRegistration:
    def test_registration(self, setup_browser):
        reg_page = register_page.RegisterPage(setup_browser)
        reg_page.create_new_registration()
        assert "completed" in reg_page.confirm_msg_box()
