# put your python code here
dict = {
    '(': ')',
    '{': '}',
    '[': ']',
    ')': ' ',
    '}': ' ',
    ']': ' ',
}

def bracketsCheck(s):
    st = []
    err = []
    for idx, c in enumerate(s):
        if c in "(){}[]":
            st.append(c)
            err.append(idx)
            if c in ")}]":
                if len(st)==1:
                    break
                # print("comparing",st[-2],st[-1])
                right = dict[st[-2]]
                if st[-1] == right:
                    st.pop()
                    st.pop()
                    err.pop()
                    err.pop()
                else:
                    break
    if len(st) == 0:
        return "Success"
    else:
        return (err[-1] + 1)


def tests():
    assert bracketsCheck("([](){([])})") == "Success"
    assert bracketsCheck("()[]}") == 5
    assert bracketsCheck("{{[()]]") == 7
    assert bracketsCheck("{{{[][][]") == 3
    assert bracketsCheck("{*{{}") == 3
    assert bracketsCheck("[[*") == 2
    assert bracketsCheck("{*}") == "Success"
    assert bracketsCheck("{{") == 2
    assert bracketsCheck("{}") == "Success"
    assert bracketsCheck("") == "Success"
    assert bracketsCheck("}") == 1
    assert bracketsCheck("*{}") == "Success"
    assert bracketsCheck("{{{**[][][]") == 3

    assert bracketsCheck("{") == 1
    assert bracketsCheck("{{{") == 3
    assert bracketsCheck("{[]") == 1
    assert bracketsCheck("[]([]") == 3
    assert bracketsCheck("{{{[][][]") == 3
    assert bracketsCheck("{{{{{{{((()))}") == 6
    assert bracketsCheck("{()}{") == 5

    assert bracketsCheck("}()") == 1
    assert bracketsCheck("()}()") == 3
    assert bracketsCheck("}()") == 1
    assert bracketsCheck("{[()]}}()") == 7
    assert bracketsCheck("dasdsadsadas]]]") == 13

    assert bracketsCheck("{}()") == "Success"
    assert bracketsCheck("({}[(((())))])") == "Success"
    assert bracketsCheck("()") == "Success"
    assert bracketsCheck("({})") == "Success"
    assert bracketsCheck("foo(bar({ <some initialization> })[i])") == "Success"

    assert bracketsCheck("([](){([])})") == "Success"
    assert bracketsCheck("()[]}") == 5
    assert bracketsCheck("{{[()]]") == 7
    assert bracketsCheck("{{{[][][]") == 3
    assert bracketsCheck("{*{{}") == 3
    assert bracketsCheck("[[*") == 2
    assert bracketsCheck("{{") == 2
    assert bracketsCheck("{{{**[][][]") == 3

print(bracketsCheck("dasdsadsadas]]]"))
tests()