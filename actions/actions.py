from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
import pandas as pd


# Load CSV once
df = pd.read_csv("data/hr_data.csv")


def get_answer(intent_name):
    result = df[df["intent"] == intent_name]
    if not result.empty:
        return result.iloc[0]["answer"]
    return "Sorry, I don't have information on this topic."


class ActionLeavePolicy(Action):
    def name(self):
        return "action_leave_policy"

    def run(self, dispatcher, tracker, domain):
        dispatcher.utter_message(text=get_answer("leave_policy"))
        return []


class ActionLeaveBalance(Action):
    def name(self):
        return "action_leave_balance"

    def run(self, dispatcher, tracker, domain):
        dispatcher.utter_message(text=get_answer("leave_balance"))
        return []


class ActionSalaryDate(Action):
    def name(self):
        return "action_salary_date"

    def run(self, dispatcher, tracker, domain):
        dispatcher.utter_message(text=get_answer("salary_date"))
        return []


class ActionApplyLeave(Action):
    def name(self):
        return "action_apply_leave"

    def run(self, dispatcher, tracker, domain):
        dispatcher.utter_message(text=get_answer("apply_leave"))
        return []


class ActionHRContact(Action):
    def name(self):
        return "action_hr_contact"

    def run(self, dispatcher, tracker, domain):
        dispatcher.utter_message(text=get_answer("hr_contact"))
        return []


class ActionWFHPolicy(Action):
    def name(self):
        return "action_wfh_policy"

    def run(self, dispatcher, tracker, domain):
        dispatcher.utter_message(text=get_answer("wfh_policy"))
        return []


class ActionHolidayList(Action):
    def name(self):
        return "action_holiday_list"

    def run(self, dispatcher, tracker, domain):
        dispatcher.utter_message(text=get_answer("holiday_list"))
        return []


class ActionResignation(Action):
    def name(self):
        return "action_resignation"

    def run(self, dispatcher, tracker, domain):
        dispatcher.utter_message(text=get_answer("resignation"))
        return []


class ActionManagerInfo(Action):
    def name(self):
        return "action_manager_info"

    def run(self, dispatcher, tracker, domain):
        dispatcher.utter_message(text=get_answer("manager_info"))
        return []


class ActionPayslip(Action):
    def name(self):
        return "action_payslip"

    def run(self, dispatcher, tracker, domain):
        dispatcher.utter_message(text=get_answer("payslip"))
        return []