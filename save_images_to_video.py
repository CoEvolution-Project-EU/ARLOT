# import cv2
# import os
# image_root ='./results/v2v4real/evaluation_multi_sensor_differentiable_kalman_filter_Car_val_all_H1_epoch_0/visualization'
# LenSequences = 9
# #LenSequences = len(os.listdir(image_root))
# fps = 24
# fourcc = cv2.VideoWriter_fourcc(*'mp4v')
# sizlen,sizheig,_ = cv2.imread(image_root+'/'+'seq_0000_frame_0000.png').shape
# saving_path='trcks_pred_gt_vid.mp4'
# videoWriter = cv2.VideoWriter(saving_path,fourcc,fps,(sizheig,sizlen))

# seq_name= 0000



# for z in range(0,147,1):
#     number_s = 'seq_%04d_frame_%04d.png' % (seq_name, z)
#     print('number_s', image_root+'/'+number_s)
#     image = cv2.imread(image_root+'/'+number_s)
#     print('image', image)
#     videoWriter.write(image)
    


# for z in range(0,114,1):
#     number_s = 'seq_0001_frame_%04d.png' % (z)
#     print('number_s', image_root+'/'+number_s)
#     image = cv2.imread(image_root+'/'+number_s)
#     print('image', image)
#     videoWriter.write(image)
        
# for z in range(0,144,1):
#     number_s = 'seq_0002_frame_%04d.png' % (z)
#     print('number_s', image_root+'/'+number_s)
#     image = cv2.imread(image_root+'/'+number_s)
#     print('image', image)
#     videoWriter.write(image)    
    
# for z in range(0,198,1):
#     number_s = 'seq_0003_frame_%04d.png' % (z)
#     print('number_s', image_root+'/'+number_s)
#     image = cv2.imread(image_root+'/'+number_s)
#     print('image', image)
#     videoWriter.write(image)      
    
# videoWriter.release()
    

# import cv2
# # Path to the uploaded video file
# video_path = './trcks_pred_gt_ego_1_vid.mp4'

# # Open the video file
# cap = cv2.VideoCapture(video_path)

# # Check if the video file was opened successfully
# if not cap.isOpened():
#     print("Error: Could not open video file.")
# else:
#     # Read and display the video frames
#     while cap.isOpened():
#         ret, frame = cap.read()
#         if ret:
#             # Display the frame
#             cv2.imshow('Video', frame)
            
#             # Exit the video display window when 'q' key is pressed
#             if cv2.waitKey(25) & 0xFF == ord('q'):
#                 break
#         else:
#             break

#     # Release the video capture object and close all OpenCV windows
#     cap.release()
# cv2.destroyAllWindows()



