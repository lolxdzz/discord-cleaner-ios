import threading
continue
self.log(f"Encontradas {len(my_messages)} mensagens suas neste lote.")
for msg in my_messages:
if self._stop:
self.log("Processo interrompido pelo usuário.")
return
if self.delete_message(msg['id']):
total_deleted += 1
self.log(f"[{total_deleted}] Deletada: {msg['id']}")
time.sleep(1.5)
else:
time.sleep(2)
self.log("Lote finalizado. Esperando 2 segundos...")
time.sleep(2)
self.log(f"Processo finalizado. Total deletado: {total_deleted}")




class XposedClearApp(toga.App):
def startup(self):
self.cleaned_worker = None
self.cleaner = None


main_box = toga.Box(style=Pack(direction=COLUMN, padding=12))


header = toga.Label('Xposed Clear', style=Pack(font_size=20, padding_bottom=6))


token_label = toga.Label('Token:', style=Pack(padding=(6, 0)))
self.token_input = toga.PasswordInput(placeholder='Cole seu token aqui', style=Pack(flex=1))


channel_label = toga.Label('Channel ID:', style=Pack(padding=(6, 0)))
self.channel_input = toga.TextInput(placeholder='Cole o Channel ID aqui', style=Pack(flex=1))


button_box = toga.Box(style=Pack(direction=ROW, padding_top=8))
self.start_button = toga.Button('Iniciar limpeza', on_press=self.on_start, style=Pack(flex=1))
self.stop_button = toga.Button('Parar', on_press=self.on_stop, style=Pack(flex=1))
self.stop_button.enabled = False
button_box.add(self.start_button)
button_box.add(self.stop_button)


log_label = toga.Label('Logs:', style=Pack(padding_top=8))
self.log_view = toga.MultilineTextInput(readonly=True, style=Pack(height=300))


main_box.add(header)
main_box.add(token_label)
main_box.add(self.token_input)
main_box.add(channel_label)
main_box.add(self.channel_input)
main_box.add(button_box)
main_box.add(log_label)
main_box.add(self.log_view)


self.main_window = toga.MainWindow(title=self.formal_name)
self.main_window.content = main_box
self.main_window.show()


def log(self, text):
# Append text to the log view safely from any thread
def append():
current = self.log_view.value or ''
timestamp = time.strftime('[%H:%M:%S] ')
self.log_view.value = current + timestamp + text + "\n"
# scroll to end - Toga will handle caret
self.main_window.app._impl.run_on_ui_thread(append)


def on_start(self, widget):
token = self.token_input.value.strip()
channel = self.channel_input.value.strip()
if not token or not channel:
self.log('Token e Channel ID são obrigatórios.')
return
self.cleaner = DiscordCleaner(token, channel, self.log)
self.cleaner._stop = False
self.worker = threading.Thread(target=self.cleaner.run, daemon=True)
self.worker.start()
self.start_button.enabled = False
self.stop_button.enabled = True
self.log('Limpeza iniciada.')


def on_stop(self, widget):
if self.cleaner:
self.cleaner.stop()
self.log('Pedido de parada enviado. Aguardando finalização...')
self.start_button.enabled = True
self.stop_button.enabled = False




def main():
return XposedClearApp('Xposed Clear', 'com.example.xposedclear')




if __name__ == '__main__':
app = main()
app.main_loop()
