def token_machine(last):
    token=1
    while token<=last:
        yield token
        token=token+1
for token in token_machine(5):
    print("Your token number is :",token)