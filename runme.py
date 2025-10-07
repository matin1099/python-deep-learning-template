import os
import subprocess

from functools import partial
import tkinter as tk


# function section
def build(flag_list:dict[str,bool] ) -> None:
    run_constraction.config(state='disabled')

    flag_list = {
        'model': model_cb_var.get(),
        'dataset': dataset_cb_var.get(),
        'loss': loss_cb_var.get(),
        'metrics': metrics_cb_var.get(),
        'optimizers': optimizers_cb_var.get(),
        'utils': utils_cb_var.get(),
        'results': results_cb_var.get(),
        'log': log_cb_var.get(),
        'run_python':run_python_cb_var.get(),
        #'requirements':req_cb_var.get(),


    }
    results={}
    for key in flag_list:
        if flag_list[key] and  key not in ['log','run_python'] :
            os.makedirs(name=key, exist_ok=True)
            pseudo_file(name=key+'/'+key+'.py',)
            pseudo_file(name=key+'/__init__.py',)
            pseudo_file(name=key+'/README.md',)
            results[key]=flag_list[key]
        elif flag_list[key] and key == 'log':
            os.makedirs(name=key, exist_ok=True)
            pseudo_file(name=key+'/README.md',)
            results[key]=flag_list[key]


    if flag_list['run_python']:

        subprocess.Popen(['python','-m', 'venv', '.venv'])
        results['run_python'] = flag_list['run_python']

    root.after(ms=100, func=result_window(results=flag_list))
    #root.destroy()


def pseudo_file(name:str,):
    """
    create a pseudo file
    :param name:
    :return: a file with pass in it.
    """
    with open(name , "w+") as f:
        f.write('pass')

def result_window(results:dict[str,bool]) -> None:
    #root.destroy()
    txt=''
    new_window = tk.Toplevel()
    new_window.title("Results")
    new_window.geometry("250x100")
    for key in results:
        if results[key] and key not in ['run_python']:
            txt += f'\n {key} is Created and Applied needed files.'
        if results[key] and key == 'run_python':
            label2=tk.Label(new_window, text="Python VENV INITED!")
        else:
            label2 = tk.Label(new_window, text="NO PYTHON ADDED!")
        if txt == '':
            txt = "Nothing to do."
    label1 = tk.Label(new_window, text=txt).grid(row=0,column=0,columnspan=4,ipadx=2,ipady=2,padx=2,pady=2)
    label2.grid(row=4,column=0,columnspan=4,ipadx=2,ipady=2,padx=2,pady=2)
    cls_btn = tk.Button(new_window, text="close",command=root.destroy).grid(row=6,column=0,columnspan=4,ipadx=2,ipady=2,padx=2,pady=2)

# loop section
root = tk.Tk()
root.title("DEEPLEARNING STRUCTURE GENERATOR")
#root.minsize(200,200)
#root.maxsize(200,400)
root.resizable(True,True)
root.geometry("300x300+50+50")

tk.Label(root, text="DeepLearning Structure Generator").grid(row=0,column=0,columnspan=4,ipadx=2,ipady=2,padx=2,pady=2)
tk.Label(root, text="Select your needs").grid(row=1,column=0,columnspan=4,ipadx=2,ipady=2,padx=2,pady=2)

# selection section

model_cb_var = tk.BooleanVar()
dataset_cb_var = tk.BooleanVar()
loss_cb_var = tk.BooleanVar()
metrics_cb_var = tk.BooleanVar()
optimizers_cb_var = tk.BooleanVar()
utils_cb_var = tk.BooleanVar()
results_cb_var =  tk.BooleanVar()
log_cb_var =  tk.BooleanVar()
req_cb_var = tk.BooleanVar()
run_python_cb_var = tk.BooleanVar()

folder_flag_dict ={
    'model':model_cb_var,
    'dataset':dataset_cb_var,
    'loss':loss_cb_var,
    'metrics':metrics_cb_var,
    'optimizers':optimizers_cb_var,
    'utils':utils_cb_var,
    'results':results_cb_var,
    'log':log_cb_var,
    'run_python':run_python_cb_var,
    #'requirements':req_cb_var,
}

model_cb = tk.Checkbutton(root,text="Model dir", variable=model_cb_var).grid(row=2,column=0,columnspan=2,ipadx=2,ipady=2,padx=2,pady=2,sticky="w")
dataset_cb = tk.Checkbutton(root,text="Dataset dir", variable=dataset_cb_var).grid(row=2,column=2,columnspan=2,ipadx=2,ipady=2,padx=2,pady=2,sticky="w")
loss_cb = tk.Checkbutton(root,text="Loss dir", variable=loss_cb_var).grid(row=3,column=0,columnspan=2,ipadx=2,ipady=2,padx=2,pady=2,sticky="w")
metrics_cb = tk.Checkbutton(root,text="Metrics dir", variable=metrics_cb_var).grid(row=3,column=2,columnspan=2,ipadx=2,ipady=2,padx=2,pady=2,sticky="w")
optimizers_cb = tk.Checkbutton(root,text="Optimizers dir", variable=optimizers_cb_var).grid(row=4,column=0,columnspan=2,ipadx=2,ipady=2,padx=2,pady=2,sticky="w")
utils_cb = tk.Checkbutton(root,text="Utils dir", variable=utils_cb_var).grid(row=4,column=2,columnspan=2,ipadx=2,ipady=2,padx=2,pady=2,sticky="w")
results_cb =  tk.Checkbutton(root,text="Results dir", variable=results_cb_var).grid(row=5,column=0,columnspan=2,ipadx=2,ipady=2,padx=2,pady=2,sticky="w")
log_cb =  tk.Checkbutton(root,text="Log dir", variable=log_cb_var).grid(row=5,column=2,columnspan=2,ipadx=2,ipady=2,padx=2,pady=2,sticky="w")
# req_cb = tk.Checkbutton(root,text="requirements file.", variable=req_cb_var).grid(row=6,column=0,columnspan=2,ipadx=2,ipady=2,padx=2,pady=2,sticky="w")
run_python = tk.Checkbutton(root,text="CREATE PYTHON VENV", variable=run_python_cb_var,bg='red').grid(row=6,column=0,columnspan=4,ipadx=2,ipady=2,padx=2,pady=2,sticky="w",)

# Run call
run_constraction = tk.Button(root, text="Build",command=partial(build,folder_flag_dict)).grid(row=7,column=0,columnspan=4,ipadx=2,ipady=2,padx=2,pady=2,sticky="wesn")





root.mainloop()

