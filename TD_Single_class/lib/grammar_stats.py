class GrammarStats:
    def __init__(self):
        pass

    def check(self, text):
        punctuation = ["!", "?", "."]
        if text == "":
            raise Exception("Please enter text to be checked")
        if text[0].isupper() and text[-1] in punctuation:
            return True
        return False

    def percentage_good(self, checked_results_list):
        # Returns:
        #   int: the percentage of texts checked so far that passed the check
        #        defined in the `check` method. The number 55 represents 55%.
        total_trues = 0
        
        for result in checked_results_list:
            if result is True:
                total_trues += 1

        trues_as_percentage = (total_trues / len(checked_results_list)) * 100

        return int(trues_as_percentage)
