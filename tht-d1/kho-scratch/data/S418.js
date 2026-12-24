makeLesson("S418", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "Khóa",
        0
      ],
      [
        "wipe",
        "Dãy"
      ],
      [
        "say",
        "Bỏ phiếu"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "if",
        [
          "=",
          [
            "var",
            "Khóa"
          ],
          0
        ],
        [
          [
            "set",
            "Khóa",
            1
          ],
          [
            "send",
            "Bỏ"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Bỏ"
      ],
      [
        "set",
        "Đã1",
        1
      ],
      [
        "push",
        1,
        "Dãy"
      ],
      [
        "set",
        "Đã2",
        1
      ],
      [
        "push",
        2,
        "Dãy"
      ],
      [
        "if",
        [
          "=",
          [
            "var",
            "Đã1"
          ],
          0
        ],
        [
          [
            "push",
            1,
            "Dãy"
          ]
        ]
      ],
      [
        "set",
        "Số",
        [
          "length",
          "Dãy"
        ]
      ],
      [
        "either",
        [
          "=",
          [
            "var",
            "Số"
          ],
          2
        ],
        [
          [
            "send",
            "Niêm"
          ],
          [
            "say",
            "Niêm"
          ]
        ],
        [
          [
            "say",
            "Thừa"
          ]
        ]
      ]
    ],
    [
      2,
      [
        "receive",
        "Niêm"
      ],
      [
        "wear",
        "Hai"
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Đã1",
    "Đã2",
    "Số"
  ],
  "lists": {
    "Dãy": []
  },
  "hiddenVars": [
    "Khóa"
  ],
  "bugs": [
    {
      "path": [
        2,
        2
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Đã1",
        0
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Đã1": 1,
    "Đã2": 1,
    "Số": 2,
    "Khóa": 1,
    "list": "1,2",
    "say": "Niêm",
    "x": -50,
    "startX": -50
  },
  "hint": "Lá thứ hai:Đổi dấu đã bỏ thành chưa bỏ.",
  "positions": [
    [
      -50,
      10
    ],
    [
      50,
      10
    ],
    [
      0,
      -40
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    55
  ],
  "layers": [
    3,
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Bạn nhỏ. Mỗi người chỉ vào hòm một lá. Lá thứ hai của cùng một người bị chặn, rồi hòm niêm khi đủ hai người.",
    "call": "Hòm niêm phong sau lượt xác nhận",
    "alt": 4
  }
});
