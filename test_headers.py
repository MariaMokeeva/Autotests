import pytest
from playwright.sync_api import expect
from typing import Dict
from base_test_class import BaseTest

class TestHeaders(BaseTest):

    def get_header(self, index):
        return self.page.locator(".rt-th").nth(index)

    def get_column_width(self, column_index: int) -> float:
        header = self.get_header(column_index)
        return header.bounding_box()['width']

    def get_all_columns_widths(self) -> list:
        widths = []
        for i in range(7):
            widths.append(self.get_column_width(i))
        return widths

    def drag_header_border(self, column_index: int, is_left_border: bool, delta_x: int):
        header = self.get_header(column_index)
        bbox = header.bounding_box()
        if is_left_border:
            x = bbox['x'] + 2
            y = bbox['y'] + bbox['height'] / 2
        else:
            x = bbox['x'] + bbox['width'] - 2
            y = bbox['y'] + bbox['height'] / 2
        self.page.mouse.move(x, y)
        self.page.mouse.down()
        self.page.mouse.move(x + delta_x, y)
        self.page.mouse.up()

    def test_01_email_right_border_changes_email_width_and_only(self):
        email_index = 3
        initial_widths = self.get_all_columns_widths()
        initial_email_width = initial_widths[email_index]
        self.drag_header_border(email_index, False, 50)
        final_widths = self.get_all_columns_widths()
        final_email_width = final_widths[email_index]
        assert final_email_width != initial_email_width
        for i in range(len(initial_widths)):
            if i != email_index:
                assert abs(final_widths[i] == initial_widths[i])
                
    def test_02_email_left_border_changes_age_width(self):
        email_index = 3
        age_index = 2
        initial_widths = self.get_all_columns_widths()
        initial_age_width = initial_widths[age_index]
        self.drag_header_border(email_index, True, 50)
        final_widths = self.get_all_columns_widths()
        final_age_width = final_widths[age_index]
        assert (final_age_width != initial_age_width)
        for i in range(len(initial_widths)):
            if i != age_index:
                assert (final_widths[i] == initial_widths[i])
                
    def test_03_first_name_right_border_resizable(self):
        first_name_index = 0
        initial_widths = self.get_all_columns_widths()
        initial_first_name_width = initial_widths[first_name_index]
        self.drag_header_border(first_name_index, False, 60)
        final_widths = self.get_all_columns_widths()
        final_first_name_width = final_widths[first_name_index]
        assert final_first_name_width != initial_first_name_width
        for i in range(len(initial_widths)):
            if i != first_name_index:
                assert abs(final_widths[i] == initial_widths[i]) 
          
    def test_04_first_name_left_border_not_resizable(self):
        first_name_index = 0
        initial_widths = self.get_all_columns_widths()
        initial_first_name_width = initial_widths[first_name_index]
        try:
            self.drag_header_border(first_name_index, True, 50)
        except Exception:
            pass
        final_widths = self.get_all_columns_widths()
        final_first_name_width = final_widths[first_name_index]
        assert abs(final_first_name_width == initial_first_name_width)
        
    def test_05_action_left_border_resizable(self):
        action_index = 6
        initial_widths = self.get_all_columns_widths()
        self.drag_header_border(action_index, True, -50)
        final_widths = self.get_all_columns_widths()
        for i in range(len(initial_widths)):
            if i == 0 or i == 1 or i == 3 or i == 5:
                assert final_widths[i] != initial_widths[i]
            else:
                assert final_widths[i] == initial_widths[i]
                
    def test_06_action_right_border_resizable(self):
        action_index = 6
        initial_widths = self.get_all_columns_widths()
        self.drag_header_border(action_index, False, 50)
        final_widths = self.get_all_columns_widths()
        for i in range(len(initial_widths)):
            assert final_widths[i] == initial_widths[i]
            

