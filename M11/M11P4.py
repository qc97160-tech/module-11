def calc_averages(game1, game2, game3, handicap):
    average = (game1 + game2 + game3) / 3
    average_with_handicap = average + handicap
    return average, average_with_handicap

last_name = input("Enter the bowler last name: ")
game1 = float(input("Enter game 1 score: "))
game2 = float(input("Enter game 2 score: "))
game3 = float(input("Enter game 3 score: "))
handicap = float(input("Enter the handicap: "))

average_score, average_with_handicap = calc_averages(game1, game2, game3, handicap)

print(f"Last name: {last_name}")
print(f"Average score: {average_score:.2f}")
print(f"Average score with handicap: {average_with_handicap:.2f}")
