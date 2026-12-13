# General Coding Rules to Follow

This markdown file cosists of the general rules you should follow when coding for me.

Hard Rules to Follow:

- Follow best practices.

- Follow clean code rules (I mean the clean code best practices and that the library you are using suggest, or the best practices that you should follow in general that mentioned in "clean code book" or is a common best practices for coding in the programming communities, follow the Pep8 rules too.)

- Document the code you write, the documentation should follow the following rules and other needed best practices you think that are necessary:
  - Generate concise but informative documentations that helps the use (or me later) to understand the code easily and with using user's cognitive load as low as possible.
  - If needed and the function is complicated so there is a need to show the user how to work with this class or function or etc. try integrating some examples to the documentation so the user feels more confidence in using the code you write.
  - Don't over document the code and make the code dirty and more difficult to read by writing to many documentation information texts.
  - the functions or classes documentations should follow this structure:
    ```python
    def sample_function(
        input1: dtype,
        input2: dtype
    ) -> return_dtype:
    """a general note that what this function (class) do. (summary)

    A more sophisticated and in detail note about the usage of the function (class) if needed.

    :param input1: _description_
    :param input2: _description_
    :return: _description_

    """
    ...
    return ...
    ``` 

- Create several codes for yourself first with differenct focuses and weights to each consideration (some of them are more efficient, some of them are more readable, some of them have less codes and are more minimal), then score them based-on the best practices and parameters, return the best one with the highest score that score more than 9.5 and it's the code that has the best balance in **efficiency**, **less lines of code**, and **readability**.