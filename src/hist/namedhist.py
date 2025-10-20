# -*- coding: utf-8 -*-
from .basehist import BaseHist
from typing import Union, Optional


class NamedHist(BaseHist):

    def __init__(self, *args, **kwargs):
        """
        Initialize NamedHist object. Axis params must contain the names.
        """
        super().__init__(*args, **kwargs)
        # Store mapping of axis names to indices
        self._axis_names = {}
        for i, axis in enumerate(self.axes):
            if hasattr(axis, 'name') and axis.name:
                self._axis_names[axis.name] = i

    def project(self, *args: Union[int, str]):
        """
        Projection of axis idx.
        """
        # Convert string names to indices
        indices = []
        for arg in args:
            if isinstance(arg, str):
                if arg in self._axis_names:
                    indices.append(self._axis_names[arg])
                else:
                    raise ValueError(f"Axis name '{arg}' not found")
            else:
                indices.append(arg)
        
        return super().project(*indices)

    def fill(self, *args, weight=None, sample=None, thread: Optional[int]=
        None, **kwargs):
        """
            Insert data into the histogram using names and return a             NamedHist object. NamedHist could only be filled by names.
        """
        # Convert named arguments to positional arguments
        if args:
            raise ValueError("NamedHist can only be filled using named arguments")
        
        # Create positional arguments based on axis order
        fill_args = [None] * len(self.axes)
        for name, value in kwargs.items():
            if name in self._axis_names:
                fill_args[self._axis_names[name]] = value
            else:
                raise ValueError(f"Axis name '{name}' not found")
        
        # Check that all axes have values
        if None in fill_args:
            missing_axes = [self.axes[i].name for i, val in enumerate(fill_args) if val is None]
            raise ValueError(f"Missing values for axes: {missing_axes}")
        
        return super().fill(*fill_args, weight=weight, sample=sample, thread=thread)

    def __getitem__(self, index):
        """
        Get histogram item.
        """
        # Convert named indices to positional if needed
        if isinstance(index, dict):
            # Convert dict of {name: slice/value} to tuple of slices/values
            new_index = [slice(None)] * len(self.axes)
            for name, value in index.items():
                if name in self._axis_names:
                    new_index[self._axis_names[name]] = value
                else:
                    raise ValueError(f"Axis name '{name}' not found")
            index = tuple(new_index)
        
        return super().__getitem__(index)

    def __setitem__(self, index, value):
        """
        Set histogram item.
        """
        # Convert named indices to positional if needed
        if isinstance(index, dict):
            # Convert dict of {name: slice/value} to tuple of slices/values
            new_index = [slice(None)] * len(self.axes)
            for name, val in index.items():
                if name in self._axis_names:
                    new_index[self._axis_names[name]] = val
                else:
                    raise ValueError(f"Axis name '{name}' not found")
            index = tuple(new_index)
        
        super().__setitem__(index, value)
