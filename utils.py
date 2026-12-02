def clean_my_list(some_list):
    '''
     Puhastab antud nimekirja elementide algusest ja lõpust tühikud ning reavahed.

    '''

    clean_list = []

    for element in some_list:
        clean_element = element.strip()
        clean_list.append(clean_element)

    return clean_list

