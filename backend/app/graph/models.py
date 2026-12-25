from pydantic import BaseModel, Field


class Preferences(BaseModel):
    destination: str | None = Field(default=None, description="Destination city or region the user wants to visit")
    num_days: int | None = Field(default=None, description="Trip length in whole days")
    budget: float | None = Field(default=None, description="Total trip budget for the whole group, as a number")
    currency: str | None = Field(default=None, description="Currency of the budget, e.g. INR, USD, EUR")
    group_size: int | None = Field(default=None, description="Number of travellers in the group")
    vibe: str | None = Field(default=None, description="Style of trip the user wants, e.g. relaxed, adventurous, party, cultural")
    dietary_needs: list[str] = Field(default_factory=list, description="Dietary restrictions or preferences, e.g. vegetarian, vegan, no pork")



class Activity(BaseModel):
    time: str | None = Field(default=None, description="Start time or part of day, e.g. '09:30' or 'morning'")
    name: str | None = Field(default=None, description="Name of the place or activity")
    description: str | None = Field(default=None, description="One or two sentences on what the traveller will do here")
    estimated_cost: float | None = Field(default=None, description="Estimated cost of this activity for the whole group, as a number in the trip currency")

class Day(BaseModel):
    day_number: int | None = Field(default=None, description="Day number within the trip, starting at 1")
    title: str | None = Field(default=None, description="Short theme for the day, e.g. 'Old Town and street food'")
    activities: list[Activity] = Field(default_factory=list, description="Activities for this day, in chronological order")

class Itinerary(BaseModel):
    destination: str | None = Field(default=None, description="Destination city or region")
    days: list[Day] = Field(description="One entry per day of the trip, in order")
    total_estimated_cost: float | None = Field(default=None, description="Sum of all activity costs for the whole trip, as a number in the trip currency")