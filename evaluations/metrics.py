def accuracy(predictions, labels):
    correct = 0
    for p, l in zip(predictions, labels):
        if l is None:
            continue
        if p.lower() == l.lower():
            correct += 1
    return correct / max(1, len([l for l in labels if l is not None]))
