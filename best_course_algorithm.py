COURSES = {
    "course_A": {"price": 39.90, "review": 68.234, "rating": 4.7, "duration": 47},
    "course_B": {"price": 48.90, "review": 123.867, "rating": 4.6, "duration": 37},
    "course_C": {"price": 54.90, "review": 234.453, "rating": 4.8, "duration": 34}
}
BEST_COURSE_IA = "course_A"

def min_value(dictionary, field):
    return min(dictionary, key=lambda k: dictionary[k][field])

def max_value(dictionary, field):
    return max(dictionary, key=lambda k: dictionary[k][field])

cheaper = min_value(COURSES, "price")
lowest_rating = min_value(COURSES, "rating")
highest_rating = max_value(COURSES, "rating")

new_courses_dic = COURSES.copy()
del new_courses_dic[lowest_rating]

best_course_choice = max_value(new_courses_dic, "duration")
final_result = best_course_choice == BEST_COURSE_IA and best_course_choice == cheaper

if final_result == True:
    print(f"Best course recommended: {best_course_choice}")
