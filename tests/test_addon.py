"""Unit tests for the Postmark notification addon."""

from app.addons.notifications.postmark.addon import PostmarkAddon


class TestPostmarkAddon:
    def test_postmark_addon_has_required_attrs(self):
        assert PostmarkAddon.addon_id == "postmark"
        assert PostmarkAddon.addon_category == "notification"
        assert PostmarkAddon.supported_channels == ["email"]
