# найти максимальное число идущих подряд одинаковых символов в строке.
def max_consecutive_elements(str):
    cur_letter = str[0]
    cur_count = 1
    max = 0
    for letter in str[1:]:
        if letter == cur_letter:
            cur_count += 1
            if (cur_count > max):
                max = cur_count
        else:
            cur_letter = letter
            cur_count = 1
    return max


## решение из курса
def max_consecutive_elements_1(input_str):
    result, cur_letter_idx = 0, 0
    while cur_letter_idx < len(input_str):
        next_letter_idx = cur_letter_idx
        while next_letter_idx < len(input_str) \
                and input_str[next_letter_idx] == input_str[cur_letter_idx]:
            next_letter_idx += 1
        result = max(result, next_letter_idx - cur_letter_idx)
        cur_letter_idx = next_letter_idx
    return result


if __name__ == '__main__':
    print(max_consecutive_elements('dfkkkkkrffffffferggrr'))
