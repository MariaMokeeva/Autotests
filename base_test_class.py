import pytest
from playwright.sync_api import Page
from typing import Dict
from time import sleep

class BaseTest:
  
    DEFAULT_DATA = {
        "firstName": "Мария",
        "lastName": "Мокеева", 
        "userEmail": "maria@example.com",
        "age": "19",
        "salary": "500000",
        "department": "IT"
    }
  
    @pytest.fixture(autouse=True)
    def setup(self, page: Page):
        self.page = page
        self.page.set_default_timeout(100000)
        retry_count = 0
        max_retries = 2
        while True:
            try:
                self.page.goto('https://demoqa.com/webtables', wait_until='domcontentloaded', timeout=30000)
                break
            except Exception as e:
                retry_count += 1
                if retry_count >= max_retries:
                    sleep(2)
    
    @property
    def add_button(self):
        return self.page.get_by_role("button", name="Add")
      
    @property
    def delete_buttons(self):
        return self.page.locator("[id^=delete]")
    
    @property
    def submit_button(self):
        return self.page.get_by_role("button", name="Submit")
      
    @property    
    def edit_buttons(self):
        return self.page.locator("[id^=edit]")
      
    @property
    def search_input(self):
        return self.page.locator("#searchBox")
      
    @property
    def search_button(self):
        return self.page.locator("[id^=search]")
    
    @property
    def next_button(self):
        return self.page.get_by_role("button", name="Next")
    
    @property
    def previous_button(self):
        return self.page.get_by_role("button", name="Previous")
      
    def fill_field(self, field_id: str, value: str):
        field = self.page.locator(f"#{field_id}")
        field.fill(value)
        
    def count_non_empty_rows(self) -> int:
        rows = self.page.locator(".rt-tbody .rt-tr:not(.rt-tr-group)")
        count = 0
        for i in range(rows.count()):
            first_name_cell = rows.nth(i).locator(".rt-td").first
            if first_name_cell.text_content().strip():
                count += 1
        
        return count
      
    def add_new_row_with_data(self, test_data: Dict[str, str]):
        self.add_button.click()
        for field, value in test_data.items():
              self.fill_field(field, value)
        self.submit_button.click()
    
    def clear_all_rows(self):
      while self.count_non_empty_rows() > 0:
          self.delete_buttons.first.click()  