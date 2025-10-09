'''Programming Set 3

This assignment will develop your ability to manipulate data.
'''

def relationship_status(from_member, to_member, social_graph):
    '''Relationship Status.

    Let us pretend that you are building a new app.
    Your app supports social media functionality, which means that users can have
    relationships with other users.

    There are two guidelines for describing relationships on this social media app:
    1. Any user can follow any other user.
    2. If two users follow each other, they are considered friends.

    This function describes the relationship that two users have with each other.

    Please see "set_3_sample_data.py" for sample data. The social graph
    will adhere to the same pattern.

    Parameters
    ----------
    from_member: str
        the subject member
    to_member: str
        the object member
    social_graph: dict
        the relationship data

    Returns
    -------
    str
        "follower" if from_member follows to_member,
        "followed by" if from_member is followed by to_member,
        "friends" if from_member and to_member follow each other,
        "no relationship" if neither from_member nor to_member follow each other.
    '''
    # Replace `pass` with your code.
    # Stay within the function. Only use the parameters as input. The function should return your answer.
    
    #who does from_member follow
    from_follow = social_graph[from_member]["following"]
    #who does to_member folow
    to_follow = social_graph[to_member]["following"]
    #cases when following
    if from_member in to_follow and to_member in from_follow:
        return "friends"
    elif to_member in from_follow:
        return "follower"
    elif from_member in to_follow:
        return "followed by"
    else:
        return "no relationship"
#Sample data
social_graph = {
    "@bongolpoc":{"first_name":"Joselito",
                  "last_name":"Olpoc",
                  "following":[
                  ]
    },
    "@joaquin":  {"first_name":"Joaquin",
                  "last_name":"Gonzales",
                  "following":[
                      "@chums","@jobenilagan"
                  ]
    },
    "@chums" : {"first_name":"Matthew",
                "last_name":"Uy",
                "following":[
                    "@bongolpoc","@miketan","@rudyang","@joeilagan"
                ]
    },
    "@jobenilagan":{"first_name":"Joben",
                   "last_name":"Ilagan",
                   "following":[
                    "@eeebeee","@joeilagan","@chums","@joaquin"
                   ]
    },
    "@joeilagan":{"first_name":"Joe",
                  "last_name":"Ilagan",
                  "following":[
                    "@eeebeee","@jobenilagan","@chums"
                  ]
    },
    "@eeebeee":  {"first_name":"Elizabeth",
                  "last_name":"Ilagan",
                  "following":[
                    "@jobenilagan","@joeilagan"
                  ]
    },
}

print(relationship_status("@joeilagan","@jobenilagan",social_graph))
#note to self: add "#" to print() when checking in ITMGT Grader to avoid an error



def tic_tac_toe(board):
    '''Tic Tac Toe.

    Tic Tac Toe is a common paper-and-pencil game.
    Players must attempt to successfully draw a straight line of their symbol across a grid.
    The player that does this first is considered the winner.

    This function evaluates a tic tac toe board and returns the winner.

    Please see "set_3_sample_data.py" for sample data. The board will adhere
    to the same pattern. The board may by 3x3, 4x4, 5x5, or 6x6. The board will never
    have more than one winner. The board will only ever have 2 unique symbols at the same time.

    Parameters
    ----------
    board: list
        the representation of the tic-tac-toe board as a square list of lists

    Returns
    -------
    str
        the symbol of the winner or "NO WINNER" if there is no winner
    '''
    # Replace `pass` with your code.
    # Stay within the function. Only use the parameters as input. The function should return your answer.
    
    #Definition
    x = len(board)
    #Check rows
    for row in board:
        if row[0] != "" and all(cell == row[0] for cell in row):
            return row[0]
    #Check columns
    for column in range(x):
        if board[0][column] != "" and all(board[row][column] == board[0][column] for row in range(x)):
            return board[0][column]
    #Check diagonal (TopL to BotR)
    if board[0][0] != "" and all(board[y][y] == board[0][0] for y in range(x)):
        return board[0][0]
    #Check diagonal (TopR to BotL)
    if board[0][x-1] != "" and all(board[y][x-1-y] == board[0][x-1] for y in range(x)):
        return board[0][x-1]
    #Win or not
    return "NO WINNER"
#Sample data
board1 = [
['X','X','O'],
['O','X','O'],
['O','','X'],
]
board2 = [
['X','X','O'],
['O','X','O'],
['','O','X'],
]
board3 = [
['O','X','O'],
['','O','X'],
['X','X','O'],
]
board4 = [
['X','X','X'],
['O','X','O'],
['O','','O'],
]
board5 = [
['X','X','O'],
['O','X','O'],
['X','','O'],
]
board6 = [
['X','X','O'],
['O','X','O'],
['X','',''],
]
board7 = [
['X','X','O',''],
['O','X','O','O'],
['X','','','O'],
['O','X','','']
]

print(tic_tac_toe(board6))



def eta(first_stop, second_stop, route_map):
    '''ETA.

    A shuttle van service is tasked to travel along a predefined circlar route.
    This route is divided into several legs between stops.
    The route is one-way only, and it is fully connected to itself.

    This function returns how long it will take the shuttle to arrive at a stop
    after leaving another stop.

    Please see "set_3_sample_data.py" for sample data. The route map will
    adhere to the same pattern. The route map may contain more legs and more stops,
    but it will always be one-way and fully enclosed.

    Parameters
    ----------
    first_stop: str
        the stop that the shuttle will leave
    second_stop: str
        the stop that the shuttle will arrive at
    route_map: dict
        the data describing the routes

    Returns
    -------
    int
        the time it will take the shuttle to travel from first_stop to second_stop
    '''
    # Replace `pass` with your code.
    # Stay within the function. Only use the parameters as input. The function should return your answer.
    
    #start at first stop
    total_time = 0
    current_stop = first_stop
    #move until destination
    while current_stop != second_stop:
        for (start,end) in route_map:
            if start == current_stop:
                total_time += route_map[(start,end)]["travel_time_mins"]
                current_stop = end
                break
    return total_time
#Sample data
legs = {
     ("upd","admu"):{
         "travel_time_mins":10
     },
     ("admu","dlsu"):{
         "travel_time_mins":35
     },
     ("dlsu","upd"):{
         "travel_time_mins":55
     }
}
legs = {
    ('a1', 'a2'): {
        'travel_time_mins': 10
    },
    ('a2', 'b1'): {
        'travel_time_mins': 10230
    },
    ('b1', 'a1'): {
        'travel_time_mins': 1
    }
}

print(eta("a1","a2",legs))