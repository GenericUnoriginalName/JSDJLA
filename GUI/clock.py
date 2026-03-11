clock_flair = ":00"
clock_flair2 = "0"
clock_time = 8

def update_clock(hours):
    global clock_time
    clock_time += hours
    if clock_time <= 9:
        clock_text = clock_flair2 + str(clock_time) + clock_flair
        print(clock_text)
    else:
        clock_text = str(clock_time) + clock_flair
        print(clock_text)


update_clock(1)
update_clock(3)