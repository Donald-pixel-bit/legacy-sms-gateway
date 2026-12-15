def send_sms(recipient, message):
    return {"to": recipient, "status": "queued"}

if __name__ == "__main__":
  print(send_sms("+234800000000", "Test alert"))
