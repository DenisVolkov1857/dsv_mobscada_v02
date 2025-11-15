# DATA LOAD
import modbus_tk.modbus_tcp as modbus_tcp


master = modbus_tcp.TcpMaster(host='192.168.0.114', port=504)
master.set_timeout(10.0)

linkStatus = False
def controller_link():
    global linkStatus

    try:
        getRegs = master.execute(slave=1,
                                 function_code=3,
                                 starting_address=8000,
                                 quantity_of_x=6,
                                 data_format='>fff')
        linkStatus = True
        print("userConnection successful")
        return getRegs

    except Exception as e:
        linkStatus = False
        print("userConnection failed:", e)
        return None

def data_processor(callback, window):
    global updateFlag

    if updateFlag:
        curData = controller_link()
        callback(curData)
        window.after(100, data_processor, callback, window)


