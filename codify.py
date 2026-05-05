import gradio as gr

def cipher_engine(input_a, input_b, mode):
    """
    input_a: The text to process
    input_b: The date object (used for key)
    mode: "Encrypt" or "Decrypt"
    """
    if input_a is None or input_a == "":
        return "Please enter text."
    if input_b is None:
        return "Please select a date."

    day_str = input_b.strftime("%d")
    month_str = input_b.strftime("%m")
    year_str = input_b.strftime("%y")

    key_digits = [
        int(day_str[0]), int(day_str[1]),
        int(month_str[0]), int(month_str[1]),
        int(year_str[0]), int(year_str[1])
    ]

    result_text = []
    key_length = len(key_digits)
    key_index = 0

    for char in input_a:
        if char.isalpha():
            raw_shift = key_digits[key_index % key_length]

            if mode == "Decode":
                shift = -raw_shift
            else:
                shift = raw_shift

            if char.isupper():
                base = ord('A')
            else:
                base = ord('a')

            processed_char = chr((ord(char) - base + shift) % 26 + base)

            result_text.append(processed_char)
            key_index += 1
        else:
            result_text.append(char)

    return "".join(result_text)

with gr.Blocks() as demo:
    gr.Markdown("### Custom Text Processor")

    with gr.Row():
        txt_input1 = gr.Textbox(label="First Input")
        date_input = gr.DateTime(
            label="Select Date",
            type="datetime",
            include_time=False
        )

    with gr.Row():
        encode_btn = gr.Button("Encode", variant="primary")
        decode_btn = gr.Button("Decode", variant="primary")

    txt_output = gr.Textbox(label="Output will appear here")

    encode_btn.click(
        fn=lambda txt, date: cipher_engine(txt, date, "Encode"),
        inputs=[txt_input1, date_input],
        outputs=txt_output
    )
    decode_btn.click(
        fn=lambda txt, date: cipher_engine(txt, date, "Decode"),
        inputs=[txt_input1, date_input],
        outputs=txt_output
    )

if __name__ == "__main__":
    demo.launch()