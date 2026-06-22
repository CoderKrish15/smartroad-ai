import math

class Tracker:
    def __init__(self):
        self.center_points = {}
        self.disappeared = {} 
        self.id_count = 0
        self.max_disappeared = 10 

    def update(self, objects_rect):
        objects_bbs_ids = []
        current_centers = []
        for rect in objects_rect:
            x1, y1, x2, y2 = rect
            cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
            current_centers.append((cx, cy, x1, y1, x2, y2))

        tracked_ids = list(self.center_points.keys())
        for obj_id in tracked_ids:
            if not current_centers:
                self.disappeared[obj_id] += 1
                if self.disappeared[obj_id] > self.max_disappeared:
                    self._remove_id(obj_id)
                continue

            best_dist, best_idx = 500, -1
            for i, (cx, cy, x1, y1, x2, y2) in enumerate(current_centers):
                dist = math.hypot(cx - self.center_points[obj_id][0], cy - self.center_points[obj_id][1])
                if dist < best_dist:
                    best_dist, best_idx = dist, i

            if best_dist < 80: 
                cx, cy, x1, y1, x2, y2 = current_centers.pop(best_idx)
                self.center_points[obj_id], self.disappeared[obj_id] = (cx, cy), 0
                objects_bbs_ids.append([x1, y1, x2, y2, obj_id])
            else:
                self.disappeared[obj_id] += 1
                if self.disappeared[obj_id] > self.max_disappeared:
                    self._remove_id(obj_id)

        for (cx, cy, x1, y1, x2, y2) in current_centers:
            self.center_points[self.id_count], self.disappeared[self.id_count] = (cx, cy), 0
            objects_bbs_ids.append([x1, y1, x2, y2, self.id_count])
            self.id_count += 1
        return objects_bbs_ids

    def _remove_id(self, obj_id):
        self.center_points.pop(obj_id, None)
        self.disappeared.pop(obj_id, None)