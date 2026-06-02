% knowledge_base.lp
% This file contains the rules for logical validation of meals based on user constraints.

% A meal is valid if it exists and no constraints are violated
valid_meal(ID) :- meal(ID, Name, Price), not violated(ID).

% 1. Budget Constraint: Violated if meal price is greater than max_budget
violated(ID) :- meal(ID, Name, Price), max_budget(Budget), Price > Budget.

% 2. Dietary Rule: Violated if a required diet is specified, but the meal lacks the dietary tag
violated(ID) :- meal(ID, _, _), require_diet(Diet), not dietary_tag(ID, Diet).

% 3. Allergy Restriction: Violated if the user has an allergy, and the meal contains that allergen
violated(ID) :- meal(ID, _, _), has_allergy(Allergen), allergen(ID, Allergen).

% 4. Meal Type Constraint: Violated if a specific meal type is required but meal lacks it
violated(ID) :- meal(ID, _, _), require_meal_type(Type), not meal_type(ID, Type).

% 5. Calorie Limit: Violated if meal calories exceed the max calories
violated(ID) :- meal_calories(ID, Cal), max_calories(MaxCal), Cal > MaxCal.

% 6. Nutrition Rule: Violated if a specific nutrition tag is required but meal lacks it
violated(ID) :- meal(ID, _, _), require_nutrition(Nut), not nutrition_tag(ID, Nut).

% 7. Ingredient Rule: Violated if a specific ingredient is required but meal lacks it
violated(ID) :- meal(ID, _, _), require_ingredient(Ing), not ingredient(ID, Ing).

% 8. Exclude Ingredient Rule: Violated if a meal contains an excluded ingredient
violated(ID) :- meal(ID, _, _), exclude_ingredient(Ing), ingredient(ID, Ing).

% 9. Flavor Rule: Violated if a specific flavor is required but meal lacks it
violated(ID) :- meal(ID, _, _), require_flavor(Flav), not flavor(ID, Flav).

% 10. Tag Rule: Violated if a specific tag is required but meal lacks it
violated(ID) :- meal(ID, _, _), require_tag(Tag), not tag(ID, Tag).

% We only want to see the valid meals in our output
#show valid_meal/1.
