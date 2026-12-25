"""
country.py - one country's COVID-19 figures, as a class.
"""


class Country:
    """Stores the numbers for one country and works things out from them."""

    def __init__(self, name, cases, deaths, population):
        self.name = name
        self.cases = cases
        self.deaths = deaths
        self.population = population

    def death_rate(self):
        """Deaths as a percentage of reported cases."""
        if self.cases == 0:              # dividing by zero would crash
            return 0
        return round(self.deaths / self.cases * 100, 2)

    def cases_per_100(self):
        """Reported cases for every 100 people."""
        if self.population == 0:
            return 0
        return round(self.cases / self.population * 100, 2)

    def summary(self):
        """One sentence about this country."""
        return (f"{self.name}: {self.cases_per_100()} reported cases per 100 people, "
                f"and {self.death_rate()}% of reported cases died.")
